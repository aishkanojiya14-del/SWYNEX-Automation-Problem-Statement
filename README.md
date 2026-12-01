# SWYNEX – Smart Warehouse Package Sorting Robot

## 1. Problem statement
Warehouses receive packages that must be sorted into destination bins. Manual sorting can be slow and may cause routing errors. This project models an automated conveyor-based sorting system that identifies each package's destination category and routes it to the matching bin.

## 2. Objective
Build a simple, repeatable simulation of a warehouse sorting workflow using Python. The simulation represents a conveyor, package arrivals, a classification step, a sorting decision, and destination bins.

## 3. Process to automate
1. A package arrives on the virtual conveyor with a package ID and destination label.
2. The simulated sensor/classifier reads the label.
3. The controller maps the label to a destination bin.
4. The actuator/sorter sends the package to the selected bin.
5. The system records whether the package was sorted correctly and updates performance metrics.

## 4. Scope and assumptions
- This is a software simulation, not a physical robot.
- Package labels are provided as input; camera-based recognition is outside the current scope.
- The sorter has three bins: NORTH, SOUTH, and EAST.
- An unknown or unreadable label is sent to a REJECT bin for manual inspection.
- Each package is processed sequentially.

## 5. Success criteria
The simulation is considered successful when:
- Every known destination is routed to its matching bin.
- Unknown labels are safely routed to REJECT.
- No package is lost or assigned to more than one bin.
- The program reports total packages, correctly sorted packages, rejected packages, and sorting accuracy.
- The test cases pass.

Sorting accuracy = (correctly sorted known packages / total known packages) × 100.

## 6. Why simulation is appropriate
A simulation allows the sorting logic to be tested safely and repeatedly without purchasing a conveyor, sensors, motors, or a robot. Package labels and arrival sequences can be changed to test normal cases and edge cases such as unknown labels. It is low-cost, easy to reproduce, and suitable for validating the control logic before any physical implementation.

## 7. Run the project
Requirements: Python 3.9 or later. No third-party libraries are required.

```bash
python main.py
```

Run tests:

```bash
python -m unittest -v
```

## 8. Expected output
The program prints the bin assignment for each package and a summary containing the number processed, correctly sorted, rejected, and the sorting accuracy.

## 9. Future enhancements
- Use a camera and an AI object-detection model to identify package labels.
- Add conveyor speed, sensor delay, and actuator timing.
- Visualize the conveyor and bins using a robotics/simulation environment.
- Add a dashboard for live performance monitoring.

## 10. Limitations
The current prototype uses predefined labels and a simplified sequential process. It does not model physical movement, collisions, motor dynamics, or real sensor noise.
