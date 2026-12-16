class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        st = []
        for a in asteroids:
            alive = True
            while alive and a < 0 and st and st[-1] > 0:
                if st[-1] < -a:
                    st.pop()                 # the one on the stack explodes
                    continue
                if st[-1] == -a:
                    st.pop()                 # both explode
                alive = False
            if alive:
                st.append(a)
        return st
