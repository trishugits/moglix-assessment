# Online Python compiler (interpreter) to run Python online.
# Write Python 3 code in this online editor and run it.

'''
Write a program: Given a string containing just the characters '(' and ')', return the length of the longest valid (well-formed) parentheses substring.
Example 1:Input: s = "(()"Output: 2 Explanation: The longest valid parentheses substring is "()".
Example 2:Input: s = ")()())"Output: 4 Explanation: The longest valid parentheses substring is "()()".
Example 3:Input: s = ""Output: 0
Constraints:
0 <= s.length <= 3 * 104
s[i] is '(', or ')'.
'''

def valid_parenthesis_length(s):
    left=right = 0
    mx= 0

    for ch in s:
        if ch=='(':
            left += 1
        else:
            right += 1
        if left==right:
            mx=max(mx, 2*left)
        elif right > left:
            left=right=0   
    left=right=0
    for ch in reversed(s):
        if ch== '(':
            left+= 1
        else:
            right +=1            
        if left==right:
            mx=max(mx, 2 * left)
        elif left>right:
            left=right=0
    return mx

s = input("Enter the string: ")
print(valid_parenthesis_length(s))
