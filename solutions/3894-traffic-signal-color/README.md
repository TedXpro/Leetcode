# [Traffic Signal Color] - Easy

**Tags:** Math, String, Simulation

[LeetCode Problem Link](https://leetcode.com/problems/traffic-signal-color/)

---

You are given an integer timer representing the remaining time (in seconds) on a traffic signal.

The signal follows these rules:


	If timer == 0, the signal is &quot;Green&quot;
	If timer == 30, the signal is &quot;Orange&quot;
	If 30 &lt; timer &lt;= 90, the signal is &quot;Red&quot;


Return the current state of the signal. If none of the above conditions are met, return &quot;Invalid&quot;.

&nbsp;
Example 1:


Input: timer = 60

Output: &quot;Red&quot;

Explanation:

Since timer = 60, and 30 &lt; timer &lt;= 90, the answer is &quot;Red&quot;.


Example 2:


Input: timer = 5

Output: &quot;Invalid&quot;

Explanation:

Since timer = 5, it does not satisfy any of the given conditions, the answer is &quot;Invalid&quot;.


&nbsp;
Constraints:


	0 &lt;= timer &lt;= 1000


