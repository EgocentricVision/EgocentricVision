# Keeping the Google Sheet in sync

The Google Sheet (tab "RisposteEgocentric") is the source of truth, but this update was made directly on `tools/egodata.csv`.
Before the next export from the Sheet, bring these changes into it, or the next export will undo them.

1. **New rows (264)**: paste the rows of `new_rows_for_sheet.csv` (without the header) at the bottom of the Sheet. Same column order as the Sheet.
2. **Edited existing rows (30)**: apply the changes below (row number = line in `egodata.csv` / the Sheet, header = row 1).
3. The two *Egocentric zone-aware action recognition* rows (UDA + DG) exist only in the repo CSV: add them to the Sheet too.

| Row | Title (old) | Field | Old value | New value |
|---|---|---|---|---|
| 267 | GoPro | Section |  | Wearable Cameras and Lifelogging |
| 267 | GoPro | Short description (1-2 lines) |  | Action camera, the most common head- or chest-mounted capture device in egocentric datasets (e.g. EPIC-KITCHENS, many Ego4D scenarios) |
| 267 | GoPro | Link page | https://gopro.com/it/it/ | https://gopro.com/ |
| 268 | Narrative clip | Title | Narrative clip | Narrative Clip |
| 268 | Narrative clip | Section |  | Wearable Cameras and Lifelogging |
| 268 | Narrative clip | Short description (1-2 lines) |  | Clip-on lifelogging camera that takes a photo every 30 seconds (2013); discontinued |
| 269 | Autographer5 | Title | Autographer5 | Autographer |
| 269 | Autographer5 | Section |  | Wearable Cameras and Lifelogging |
| 269 | Autographer5 | Short description (1-2 lines) |  | Wearable lifelogging camera with sensor-triggered automatic capture (2013); discontinued |
| 270 | Microsoft SenseCam | Section |  | Wearable Cameras and Lifelogging |
| 270 | Microsoft SenseCam | Short description (1-2 lines) |  | Microsoft Research lifelogging camera with sensor-triggered capture (2004), precursor of modern lifelogging research |
| 271 | SMI eye-tracker | Title | SMI eye-tracker | SMI Eye Tracking Glasses |
| 271 | SMI eye-tracker | Section |  | Eye Trackers |
| 271 | SMI eye-tracker | Short description (1-2 lines) |  | Wearable eye tracker with scene camera by SensoMotoric Instruments (used e.g. for EGTEA Gaze+); discontinued after the Apple acquisition in 2017 |
| 272 | ASL Mobile eye | Title | ASL Mobile eye | ASL Mobile Eye |
| 272 | ASL Mobile eye | Section |  | Eye Trackers |
| 272 | ASL Mobile eye | Short description (1-2 lines) |  | Head-mounted eye tracker with scene camera by Applied Science Laboratories, used in early egocentric gaze studies |
| 273 | Tobii eye-tracker | Title | Tobii eye-tracker | Tobii Pro Glasses |
| 273 | Tobii eye-tracker | Section |  | Eye Trackers |
| 273 | Tobii eye-tracker | Short description (1-2 lines) |  | Tobii wearable eye trackers with scene camera, IMU and gaze sampling up to 100 Hz (Pro Glasses 3, 2020) |
| 273 | Tobii eye-tracker | Link page | https://www.tobii.com/ | https://www.tobii.com/products/eye-trackers/wearables/tobii-pro-glasses-3 |
| 274 | Pupil Invisible | Section |  | Eye Trackers |
| 274 | Pupil Invisible | Short description (1-2 lines) |  | Calibration-free eye-tracking glasses by Pupil Labs (2019), succeeded by Neon |
| 274 | Pupil Invisible | Link page | https://pupil-labs.com/ | https://pupil-labs.com/products/invisible |
| 275 | Microsoft Hololens 2 | Title | Microsoft Hololens 2 | Microsoft HoloLens 2 |
| 275 | Microsoft Hololens 2 | Section |  | AR / MR Headsets and Display Glasses |
| 275 | Microsoft Hololens 2 | Short description (1-2 lines) |  | AR headset with RGB, depth, IMU and eye tracking, raw sensor access via Research Mode (2019); production ended in 2024 |
| 276 | Google Glass | Section |  | AR / MR Headsets and Display Glasses |
| 276 | Google Glass | Short description (1-2 lines) |  | Monocular display glasses with camera (2013); Enterprise Edition discontinued in 2023 |
| 277 | Vusix Blade | Title | Vusix Blade | Vuzix Blade |
| 277 | Vusix Blade | Section |  | AR / MR Headsets and Display Glasses |
| 277 | Vusix Blade | Short description (1-2 lines) |  | AR smart glasses with waveguide display and camera, for enterprise use |
| 278 | Magic Leap | Section |  | AR / MR Headsets and Display Glasses |
| 278 | Magic Leap | Short description (1-2 lines) |  | Optical see-through AR headsets (Magic Leap 2, 2022) with eye tracking and depth sensing |
| 279 | Nreal Light | Title | Nreal Light | XREAL (ex Nreal) |
| 279 | Nreal Light | Section |  | AR / MR Headsets and Display Glasses |
| 279 | Nreal Light | Short description (1-2 lines) |  | Tethered AR display glasses (Nreal Light 2019, XREAL Air / One series); Nreal rebranded as XREAL in 2023 |
| 279 | Nreal Light | Link page | https://www.nreal.ai/ | https://www.xreal.com/ |
| 280 | Epson Moverio | Section |  | AR / MR Headsets and Display Glasses |
| 280 | Epson Moverio | Short description (1-2 lines) |  | Binocular see-through smart glasses for industrial and assisted-reality use |
| 281 | Realwear | Title | Realwear | RealWear |
| 281 | Realwear | Section |  | AR / MR Headsets and Display Glasses |
| 281 | Realwear | Short description (1-2 lines) |  | Voice-controlled head-mounted computers with monocular display and camera for industrial frontline workers |
| 282 | TCL Smart Glasses Thunderbird | Title | TCL Smart Glasses Thunderbird | TCL / RayNeo Display Glasses |
| 282 | TCL Smart Glasses Thunderbird | Section |  | AR / MR Headsets and Display Glasses |
| 282 | TCL Smart Glasses Thunderbird | Short description (1-2 lines) |  | Display glasses by TCL and its RayNeo brand (NxtWear, RayNeo Air / X series) |
| 283 | OrCam | Section |  | Assistive Devices |
| 283 | OrCam | Short description (1-2 lines) |  | OrCam MyEye: clip-on camera for blind and low-vision users that reads text and recognizes faces and products |
| 283 | OrCam | Link page | https://www.orcam.com/it/ | https://www.orcam.com/en-us/orcam-myeye-3-pro |
| 284 | Xiaomi Smart Glasses | Title | Xiaomi Smart Glasses | Xiaomi AI Glasses |
| 284 | Xiaomi Smart Glasses | Section |  | AI / Camera Glasses |
| 284 | Xiaomi Smart Glasses | Short description (1-2 lines) |  | Camera and audio AI glasses by Xiaomi (2025) |
| 284 | Xiaomi Smart Glasses | Link page |  | https://www.mi.com/global/ |
| 285 | Ray-Ban Stories | Section |  | AI / Camera Glasses |
| 285 | Ray-Ban Stories | Short description (1-2 lines) |  | First Meta and Ray-Ban camera glasses (2021), succeeded by Ray-Ban Meta |
| 285 | Ray-Ban Stories | Link page | https://www.ray-ban.com/italy/ray-ban-stories | https://en.wikipedia.org/wiki/Ray-Ban_Meta |
| 286 | dynaEdge | Section |  | AR / MR Headsets and Display Glasses |
| 286 | dynaEdge | Short description (1-2 lines) |  | Dynabook AR smart glasses tethered to a Windows mini-PC, for enterprise use |
| 287 | Apple Vision Pro | Section |  | AR / MR Headsets and Display Glasses |
| 287 | Apple Vision Pro | Short description (1-2 lines) |  | Mixed-reality headset (2024; M5 refresh 2025) with 12 cameras, LiDAR and eye tracking; enterprise APIs give access to the main camera |
| 288 | Alpha Glass | Section |  | AR / MR Headsets and Display Glasses |
| 289 | GWD HiiDii | Section |  | AR / MR Headsets and Display Glasses |
| 290 | Spectacles | Title | Spectacles | Snap Spectacles |
| 290 | Spectacles | Section |  | AI / Camera Glasses |
| 290 | Spectacles | Short description (1-2 lines) |  | Snap camera glasses (2016 onwards); the 5th generation (2024) is a see-through AR developer kit with 4 cameras and hand tracking |
| 290 | Spectacles | Link page | https://www.spectacles.com/it/shop/spectacles-3/ | https://www.spectacles.com/ |
| 344 | ProjectAria | Title | ProjectAria | Project Aria (Gen 1) |
| 344 | ProjectAria | Section |  | Research Glasses |
| 344 | ProjectAria | Short description (1-2 lines) |  | Meta research glasses (2020): RGB camera, 2 SLAM cameras, 2 eye-tracking cameras, IMUs, 7 microphones, with Machine Perception Services (SLAM, eye gaze, hand tracking). Used for Aria Everyday Activiti |
| 344 | ProjectAria | Link page | https://about.meta.com/it/realitylabs/projectaria/ | https://www.projectaria.com/ |
| 557 | Challenges and Trends in Egocentric Vision: A Survey | Conference |   | Machine Intelligence Research |
| 557 | Challenges and Trends in Egocentric Vision: A Survey | Year | 2025 | 2026 |
| 559 | Viewpoint Rosetta Stone: Unlocking Unpaired Ego-Exo Videos f | Link paper | https://docs.google.com/forms/d/e/1FAIpQLSesy9bTTjxoPJsw3PqAs3NMb_Fcp8_DbN0kRLBk2VQC3UK26w | https://openaccess.thecvf.com/content/CVPR2025/html/Luo_Viewpoint_Rosetta_Stone_Unlocking_Unpaired_Ego-Exo_Videos_for_View-invariant_Representation_CVPR_2025_paper.html |
| 559 | Viewpoint Rosetta Stone: Unlocking Unpaired Ego-Exo Videos f | Link page |  | https://vision.cs.utexas.edu/projects/ViewpointRosetta/ |
| 571 | Dyn-HaMR: Recovering 4D Interacting Hand Motion from a Dynam | Sub-section |  | Hand-Object Interactions |
| 571 | Dyn-HaMR: Recovering 4D Interacting Hand Motion from a Dynam | Short description (1-2 lines) | Hand-Object Interactions |  |
| 574 | EgoLife: Towards Egocentric Life Assistant | Section | Assistive Egocentric Vision | Asssitive Egocentric Vision |
| 594 | Novel Diffusion Models for Multimodal 3D Hand Trajectory Pre | Sub-section |  | Hand-Object Interactions |
| 594 | Novel Diffusion Models for Multimodal 3D Hand Trajectory Pre | Short description (1-2 lines) | Hand-Object Interactions |  |

## New conventions introduced

- **Devices** now use the `Section` column as device type: `Research Glasses`, `AI / Camera Glasses`, `AR / MR Headsets and Display Glasses`, `Eye Trackers`, `Wearable Cameras and Lifelogging`, `Assistive Devices` (rows without a type go under "Other"), and `Short description` is printed after the link.
- `tools/generate_main_readme.py` builds the README of the `main` branch (`tools/README_MAIN.md`) from the CSV: surveys + papers of the last two years grouped by venue.
