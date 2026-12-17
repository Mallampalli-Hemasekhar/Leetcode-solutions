class Solution(object):
    def simplifyPath(self, path):
        """
        :type path: str
        :rtype: str
        """
        path=path.split("/")
        stack=[]
        for i in path:
            if i=="" or i==".":
                continue
            if i=="..":
                if stack: stack.pop()
            else:
                stack.append(i)
        return "/"+"/".join(stack)