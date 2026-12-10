# ROS1 GPS-Denied Navigation and State Estimation


ROS1 Noetic project: SLAM mapping, autonomous navigation (`move_base`), waypoint missions,
and (upcoming) sensor fusion, VIO and a PX4 SITL drone demo.

## Status

- [x] Phase 1: gmapping SLAM, saved map, `move_base` navigation, waypoint node
- [ ] Phase 2: C++ waypoint manager + RViz markers
- [ ] Phase 3: ESP32-S3 IMU / STM32 motor-encoder node over rosserial
- [ ] Phase 4: robot_localization EKF + evo error analysis
- [ ] Phase 5: VIO in simulation
- [ ] Phase 6: PX4 SITL + MAVROS with external vision input

## Run (Phase 1)

1. `roslaunch turtlebot3_gazebo turtlebot3_world.launch`
2. `roslaunch turtlebot3_navigation turtlebot3_navigation.launch map_file:=<path to my_nav_sim/maps/tb3_world.yaml>`
3. Set the initial pose in RViz (2D Pose Estimate)
4. `roslaunch my_nav_sim waypoint_nav.launch`
