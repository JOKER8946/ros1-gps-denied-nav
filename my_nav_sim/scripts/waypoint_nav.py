#!/usr/bin/env python3
import math
import rospy
import actionlib
from move_base_msgs.msg import MoveBaseAction, MoveBaseGoal


def make_goal(x, y, yaw):
    goal = MoveBaseGoal()
    goal.target_pose.header.frame_id = "map"
    goal.target_pose.header.stamp = rospy.Time.now()
    goal.target_pose.pose.position.x = x
    goal.target_pose.pose.position.y = y
    goal.target_pose.pose.orientation.z = math.sin(yaw / 2.0)
    goal.target_pose.pose.orientation.w = math.cos(yaw / 2.0)
    return goal


def main():
    rospy.init_node("waypoint_nav")
    waypoints = rospy.get_param("~waypoints")
    client = actionlib.SimpleActionClient("move_base", MoveBaseAction)
    rospy.loginfo("Waiting for move_base...")
    client.wait_for_server()

    for i, (x, y, yaw) in enumerate(waypoints):
        rospy.loginfo("Going to waypoint %d: (%.2f, %.2f)", i, x, y)
        client.send_goal(make_goal(x, y, yaw))
        client.wait_for_result()
        state = client.get_state()
        rospy.loginfo("Waypoint %d finished with state %d (3 = reached)", i, state)

    rospy.loginfo("All waypoints done.")


if __name__ == "__main__":
    main()
