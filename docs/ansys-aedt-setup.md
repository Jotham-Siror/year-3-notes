# Ansys Electronics Desktop — setup and known traps

Reference for driving Ansys Electronics Desktop (AEDT) from Claude Code via the `pyaedt-mcp`
server. Everything here was measured on this machine on 14 September 2026, not taken from
documentation.

**Installed:** AEDT 2025.2 **Student edition**, at
`C:\Program Files\ANSYS Inc\ANSYS Student\v252\AnsysEM`.
The `SV` in the version string and in `ANSYSEMSV_ROOT252` is what marks it as the student
build. The GUI executable is `ansysedtsv.exe`, not `ansysedt.exe`.

---

## Starting a session

**AEDT must be started by hand before asking Claude for any AEDT work.** Run:

```powershell
Start-Process "C:\Program Files\ANSYS Inc\ANSYS Student\v252\AnsysEM\ansysedtsv.exe" -ArgumentList "-grpcsrv","50051"
```

Allow roughly 80 seconds from cold before the port is listening. Claude then attaches with
`connect_to_aedt(port=50051, non_graphical=False)`.

To open straight onto a project, append its path as a third argument:

```powershell
Start-Process "C:\Program Files\ANSYS Inc\ANSYS Student\v252\AnsysEM\ansysedtsv.exe" -ArgumentList "-grpcsrv","50051","`"C:\path\to\project.aedt`""
```

If the machine restarted while a project was open, AEDT leaves a stale `<project>.aedt.lock`
beside it and will refuse to open the project or open it read-only. Delete the lock first.

### Why it can't start AEDT itself

`launch_aedt` cannot open a student installation, and no argument fixes it. In
`ansys-aedt-mcp` 0.2.1 the tool builds its PyAEDT `Desktop` call from only `non_graphical`,
`new_desktop` and `version` — there is **no `student_version` flag**. Left to auto-detect, it
resolves the version as `2025.2SV`, and PyAEDT's own version parser rejects the `SV` suffix.

Every route fails:

| Passed | Result |
|---|---|
| `252` | "2025.2 is not installed" |
| `2025.2SV` | "Version argument is not valid" |
| nothing (auto-detect) | "Version argument is not valid" |

`connect_to_aedt` works because it forwards a version only when explicitly given, so it never
reaches the parser. The `--version 252` argument in the server registration is inert on this
path.

### Server registration

Registered at **user scope** in `~/.claude.json`, so the terminal CLI and the desktop app
share one entry. It points at an installed executable rather than `uvx`:

```
C:\Users\kings\.local\bin\ansys-aedt-mcp.exe --version 252 --graphical
```

This matters: the package pulls **184 dependencies**, and a cold `uvx` resolve exceeds the
30-second connection budget and fails with `CONNECT_TIMEOUT` even though the server is
healthy. Installed with `uv tool install`, startup is a steady ~7.5 s and survives
`uv cache clean`. If it ever reverts to `uvx`, re-add it from a terminal with no Claude
sessions open — a running session can overwrite `~/.claude.json` when it exits.

`claude_desktop_config.json` is the Claude **chat** app's config and has no effect here.

---

## Traps that fail silently

Each of these reports success while doing the wrong thing.

### 1. A bare voltage number means millivolts

The one that can quietly ruin a result.

```python
assign_voltage(plate, amplitude=10)     # writes "10mV"  -- 1000x too small
assign_voltage(plate, amplitude="10V")  # correct
```

PyAEDT documents the argument as *"amplitude in mV"* and appends the unit to any plain
number. Nothing raises. The same applies to `assign_voltage_drop`.

**Habit worth keeping: after any excitation is set, read it back before solving.**
`export_config` shows the stored value.

### 2. `export_results` overwrites

`output_path` is a **file**, not a directory. Three exports sent to one folder all report
success and only the last survives. Give every export its own filename.

### 3. `run_python_code` discards `print()`

It returns only a variable named `result`, so assign to it:

```python
result = json.dumps(info, indent=2)
```

If the code raises, output from before the exception is lost too. It also keeps **no state
between calls** — every call is a fresh namespace, so each must be self-contained.

### 4. `run_python_script` returns almost nothing

Just `Result: 0`. No stdout, and no sign of an exception inside the script — a script that
fails halfway still reports success. Have it write to a file and read the file back.

### 5. New projects are created in the OneDrive folder

`create_design` writes to `C:\Users\kings\OneDrive\Documentos\Ansoft\`, regardless of where
you later `save_as` — that makes a *copy* and leaves the original behind, still syncing.
Solver results can be large. Save somewhere local up front, then delete the original.

### 6. Icepak: gravity, radiation and ambient settings all default wrong or silently invert

Found 14 September 2026 building the MEC 3105 §4.9 heat-sink tutorial. Every one of these
produced a plausible-looking result with no error; all were caught by reading the setting back.

- **`edit_design_settings(gravity_dir=N)` numbers the directions 0,1,2 = −X,−Y,−Z and
  3,4,5 = +X,+Y,+Z.** Passing `5` for "−Z" stored gravity pointing *up*. Read back
  `design_settings["GravityVec"]` and `["GravityDir"]` — the correct pair for a flat board
  is `Global::Z` / `Negative`.
- **The radiation ambient is a separate setting.** `edit_design_settings(ambient_temperature=
  "25cel")` sets `AmbTemp` only; `AmbRadTemp` stays at its default **20 °C**. With radiation
  on, the board and the air next to it then come out *below* the 25 °C air ambient — the model
  is radiating to a colder sky than it sits in. Set `design_settings["AmbRadTemp"] = "25cel"`
  explicitly.
- **A new Icepak setup has `Include Gravity` and `Radiation Model` both off.** Set them with
  `setup.props["Include Gravity"] = True`, `setup.props["Radiation Model"] = "Discrete
  Ordinates Model"`, then `setup.update()`. Without gravity there is no natural convection at
  all and the solve still reports success.
- **PyAEDT reads setup properties from the saved project file, not the live design.** A fresh
  `Icepak()` handle shows a setup with zero properties until the project has been saved.
  Save, then read back.
- **`add_surface_material` can report a `SurfaceMaterial` object that isn't in the project.**
  On the first attempt the objects accepted the name `eps085` while
  `materials.surface_material_keys` still listed only the default steel surface. Re-add, then
  confirm from AEDT's own property tab:
  `oeditor.GetPropertyValue("Geometry3DAttributeTab", name, "Surface Material")`.
- **Power on a block takes the unit in the string**, `assign_solid_block(obj,
  power_assignment="5W")`. It read back as `5W`; what a bare `5` becomes was not tested.
- **`export_mesh_stats` / `ExportMeshStats` is unsupported for Icepak** (gRPC error). The cell
  count is in the newest `*.profile` file under `<project>.aedtresults/<design>.results/`,
  in the `Total Cells` footnote.
- **Long solves must be launched non-blocking.** `analyze_setup(name, blocking=False)`, then
  poll `desktop_class.are_there_simulations_running` from separate `run_python_code` calls
  of ≤110 s each. A four-minute blocking solve would outlive one call. Final residuals come
  from `post.get_solution_data([...], report_category="Residual")` — the final value only,
  not the history; the iteration count is the first line of `*/current.iter`.

### 7. Mesh regions: a box that cuts a solid deletes part of it

Found 12 October 2026 on the MEC 3105 PV-inverter lab (Joseph's Lab 4). All silent.

- **A mesh sub-region that cuts partway through a solid removes the part of the solid inside
  it.** A refinement box from Y = 15 mm over a baseplate at Y = 20–25 mm left a 220 × 20 mm
  notch of *air* in the plate. The solve converged, the energy balance closed, and nothing
  warned. It showed up only as a white patch in a surface field plot, and was confirmed by
  sampling `export_field_file(..., sample_points=...)` inside the plate (45 °C there, 173 °C
  elsewhere). Keep refinement boxes clear of solids, or touching a face, or wholly
  containing them; `lab4-pv-inverter/partb.py` asserts it.
- **`obj.model = False` does nothing.** `Object3d` has no `model` property, so the
  assignment just sets a Python attribute. Use
  `modeler.set_object_model_state([name], model=False)` and read back
  `GetPropertyValue("Geometry3DAttributeTab", name, "Model")`.
- **A mesh region on a 2D sheet on the cabinet boundary is refused**: `r.update()` returns
  `False` and the region stays on auto, with only a "Property Command is read-only"
  warning. Put the region on a non-model box over the opening instead.

### 8. Scripting from one Python process

- **After `release_desktop()`, a new `Icepak(...)` in the same process fails** with
  "Specified version 2025.2 is not installed" (the student-version parser trap again). Open
  as many handles as needed, and detach once at the end.
- **Monitor histories:** `<design>.results/DV*_S<n>_MON<id>_V*.sd` holds one value per
  iteration for the monitor with that `ID`, which is stored in the design's
  `IcepakMonitors` block in the saved `.aedt`. `monitor.all_monitors` lists them in a
  different order, and the `SOL<n>_MON` files hold only the final value.
  `get_solution_data(..., report_category="Monitor")` returns only the final value too.
- **The energy balance is in the newest `*.SOV`** beside the results: heat flow per boundary
  (negative = leaving), mass and volume flow through each opening, and input power per
  block. Openings report enthalpy flow against a 25 °C reference, so the heat the air carries
  away is outlet plus inlet. Check it sums to the input power.

### 9. Pictures of a model whose height is Y

AEDT's standard views all keep Z up. When the sheet makes Y the height, every oblique view
(isometric, dimetric, trimetric) looks at the model from below. Use the orthographic views:
`top` looks along −Z (X right, Y up), `back` looks down −Y (a plan view, X to the left),
`right` looks along −X and needs turning upright. `transparency = 1` does not hide an object:
it is painted white over whatever lies behind it. Use `display_wireframe = True`.

### Smaller ones

- Solution types need the enum's **value** spelling, not its attribute name:
  `"ElectrostaticXY"` works; `"ElectroStaticXY"` raises `KeyError: 'ElectroStatic'`.
- `screenshot` defaults to `open_viewer=True` and will pop an image viewer onto the screen.
  Pass `False`.
- `disconnect_from_aedt(close_desktop=True)` closes the whole desktop, and `clear_aedt()`
  closes **every open project by default**. On a session with real work, detach with
  `close_desktop=False` and don't call `clear_aedt` at all.
- Connecting on port 50051 attaches to whatever session is already running — during
  coursework that is the live design, not a scratch one.

---

### Smaller ones (continued)

- **The Start-menu shortcuts start AEDT without `-grpcsrv`.** The Twin Builder one also
  passes `-config "Twin Builder"` and pops a dialog offering to hide every other design type;
  answer **No**. An instance started that way cannot be attached to. Check
  `Get-NetTCPConnection -LocalPort 50051` before assuming a running AEDT is usable.
- **AEDT writes `batch.log` into the launching shell's working directory and holds it open.**
  Started from inside a project folder, it blocks renaming or deleting that folder until AEDT
  exits. Launch with `-WorkingDirectory` set to the repo root.
- **A renamed `.aedt` opens as a normal project** (28 Sep 2026): copying the project file under
  a new name and opening the copy gave all three designs intact. Without its `.aedtresults` it
  opens unsolved, which is fine for pictures and for a lean submission zip.
- **Copied results can show SOLVED with no loadable fields.** The IGBT project's Config C folder
  holds a `.Field` at a different version (V145) from its mesh/restart/profile files (V133).
  AEDT titles the design SOLVED, but the fields calculator raises *script macro error* and a
  field plot exports as bare wireframe with no legend. Re-solve the design. After such a
  `get_scalar_field_value` failure the design's modeler is poisoned for the rest of the session
  (`SetActiveEditor("3D Modeler")` fails): close and reopen the project.
- **PyAEDT direct, without the MCP** (the MCP server drops off when it disconnects): the MCP's
  own venv has PyAEDT 1.5.1 at
  `%APPDATA%/uv/tools/ansys-aedt-mcp/Scripts/python.exe`.
  `Desktop(non_graphical=False, new_desktop=False, port=50051)` attaches; `project_list` is a
  property; detach with `release_desktop(close_projects=False, close_on_exit=False)`.
- **Model pictures:** `app.post.export_model_picture(full_name, orientation="isometric" | "top"
  | "front" | "right", show_axis=False, show_grid=False, show_ruler=False, width=1600,
  height=1000)`. Set solid objects' `transparency = 0` first (the IGBT solids sit at 0.8 and
  render ghostly), then `close_project(name, save=False)` to discard the change.
- **Field-plot colour scale** (the lab sheet wants one scale across comparison cases):
  `fs = plot.folder_settings; fs.scale_settings.scale_type = "MinMax"`, then **mutate**
  `mm = fs.scale_settings.scale_settings; mm.min_value, mm.max_value, mm.n_levels = ...` and
  `fs.update()`. Assigning a new `MinMaxScale(...)` to `scale_settings` is accepted and then
  silently discarded on the next read, so the export keeps the old range. There is no
  `change_field_plot_scale` on the Icepak post-processor in 1.5.1. Then
  `export_field_jpg(path, plot_name, folder, orientation=..., show_axis=False, ...)`, and
  read the legend in the image, not the return value.
  **`folder_settings` is `None` on a plot created in the same handle** — save the project,
  open a fresh `Icepak(...)` handle, then fetch `post.field_plots[name].folder_settings`
  (4 Oct 2026).
- **`mesh.generate_mesh()` leaves Icepak's mesh preview on screen, and it is baked into every
  later `export_field_jpg` / `export_model_picture`** as a grey gridded plane. Nothing in the
  export arguments hides it; `close_project(name, save=True)` and reopening clears it. Solves
  that mesh as part of `analyze_setup` do not leave it (4 Oct 2026).
- **On the app object, detach is `release_desktop(close_projects=False, close_desktop=False)`.**
  `close_on_exit` belongs to the `Desktop` object only; passed to `Icepak(...).release_desktop`
  it raises `TypeError` after the work is done (4 Oct 2026).
- **A solid face lying on the region boundary drags field minima.** Bars flush with an opening
  or region wall report a volume `Minimum` tens of degrees low (76 °C in a 110 °C copper bar)
  from node interpolation at the boundary; maxima and centreline samples are unaffected.
  Sample with `post.export_field_file(..., sample_points=[[x, y, z], ...])` (points in model
  units) before trusting a minimum (4 Oct 2026).
- **An open project holds `.semaphore` files in its `.aedtresults`**, so zipping it raises
  `PermissionError`. They are runtime locks; skip them with the `.lock` files. A zip made that
  way reopened with all fields loadable (4 Oct 2026).

## Student licence solver limits

**Measured, not quoted.** The cap is per-solver; do not carry a number across solvers.

> **Only HFSS, Maxwell 2D and Icepak have been exercised, and HFSS was chosen on an assumption
> about intended use that was never confirmed.** The solver actually in use for coursework is
> **Icepak** (MEC 3105 Thermodynamics). Circuit, Twin Builder, Q2D, Q3D, Maxwell 3D and
> HFSS 3D Layout are **unmeasured**. If work starts in one of those, measure it there using the
> method at the end of this section before relying on any figure here.

### HFSS — capped

AEDT refuses the solve outright:

> `Mesh size (64185 volume elements) is greater than the limit for simulation in
> Ansys Electronics Desktop Student.`

| | Tetrahedra |
|---|---|
| Largest that solved | **49,628** |
| Smallest refused | **64,185** |

**Working rule: keep HFSS under 50,000 tetrahedra.**

The refusal happens *before* solving, so the cost is wasted meshing time (about a minute),
not a wasted solve. Nothing is corrupted and no partial result is produced.

### Maxwell 2D — not capped in the same way

An electrostatic model solved **362,264 elements** in about two minutes with no complaint —
roughly seven times the HFSS ceiling.

### Icepak — above 274k cells, ceiling unmeasured

A natural-convection CFD model (board, MOSFET, finned sink, open air box, radiation on)
solved at **34,780 cells** and again at **107,387 cells** with no complaint. On 12 October
2026 a forced-convection enclosure at Mesher-HD level 5 solved at **274,800 cells**
(854 s, 251 iterations). The ceiling itself was not probed. Mesher-HD global resolution 3 gave the first count, resolution 4 the
second — roughly 3× per step, so resolution 5 is the obvious next probe if a cap is needed.

### Timing on this machine

| Solver | Elements | Time |
|---|---|---|
| HFSS | 46,081 | 61 s |
| Maxwell 2D | 362,264 | 121 s |
| Icepak (steady, laminar, DO radiation) | 34,780 | 113 s, ~101 iterations |
| Icepak (same) | 107,387 | 225 s, 139 iterations |
| Icepak (busbar panel, laminar, DO radiation) | 138,096 | 334 s, 316 iterations |

Mesh coarsely first and check the element count before refining. Adaptive meshing left
unattended can walk into the HFSS ceiling on the third or fourth pass, after the wait.

### Re-measuring this

If a future AEDT version changes the limits: build a simple model, add
`mesh.assign_length_mesh` with a shrinking `maximum_length`, and solve with
`analyze_setup(..., revert_to_initial_mesh=True)`.

**That flag is essential.** Without it the previous mesh is silently reused and every
refinement returns an identical element count — which looks exactly like a licence cap and is
not one. This produced a convincing false reading of "15,000" before it was caught; the real
figure was more than three times that. Read the ceiling off the refusal message, which states
the attempted element count.

---

## Verified working

All 20 MCP tools were exercised on 14 September 2026. Nineteen work; `launch_aedt` is the
exception above.

The full chain was confirmed end to end on a Maxwell 2D electrostatic model — geometry,
materials, boundaries, capacitance matrix, solve, post-processing, and a save/close/reopen
round-trip. Two parallel plates 20 mm wide, 10 mm apart returned

$$C_{11} = 31.02\ \text{pF/m}$$

against an ideal parallel-plate value of $\varepsilon_0 w/d = 17.7$ pF/m — a ratio of 1.75,
which is what fringing gives when the gap is half the plate width. The off-diagonal term was
exactly $-C_{11}$, as required. The numbers are real, not just green ticks.

**Icepak was confirmed end to end on 14 September 2026** on the MEC 3105 §4.9 tutorial —
geometry, materials, a 5 W block source, openings, surface emissivity, gravity, Discrete
Ordinates radiation, Mesher-HD, a converged steady solve, field-summary temperatures, a point
monitor, and JPG export of surface and cut-plane plots. Junction **68.9 °C** at 25 °C ambient,
$R_{ja} = 8.8$ K/W, mesh-independent to 0.2 K. Project and results:
`Semester 1/thermodynamics/ansys/icepak-tutorial/`. Everything ran through `run_python_code` with a fresh
`Icepak(project=..., design=...)` handle per call; the only MCP tools used besides that were
`connect_to_aedt`, `create_design` and `save_project`.
