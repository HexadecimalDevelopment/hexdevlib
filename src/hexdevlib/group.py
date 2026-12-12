import random

class Grouping[T]:
    def __init__(self):
        self.roster = []
        self.groups = []
        self.groupsize = 0

    def add(self, items: list[T]):
        self.roster.extend(items)

    def group(self, size: int, adjustments: list = None):
        temp = []
        self.groupsize = size
        ungrouped = self.roster.copy()

        if len(self.roster) % self.groupsize != 0:
            raise ValueError("Number of items in roster does not divide by size of groups")

        if adjustments:
            for adjustment in adjustments:

                if len(adjustment) != self.groupsize:  # check length of all adjustments
                    raise IndexError("All adjustment sizes must be the same as the size of groups")
                
                if not isinstance(adjustment, list):  # make sure each adjustment is a valid list
                    raise TypeError("Adjustments must be a list of lists, one for each adjustment")
                
                for i in adjustment:
                    if i not in self.roster:  # check if each adjustment item is in the roster
                        raise ValueError(f"{i} is not in roster")
                    
                    del ungrouped[ungrouped.index(i)]  # remove adjustment item from the ungrouped

                self.groups.append(adjustment)  # append to groups


        while len(ungrouped) > 0:

            for i in range(0, self.groupsize):
                choice = random.choice(ungrouped)  # pick a random item from the ungrouped
                temp.append(choice)  # append it to the current group
                del ungrouped[ungrouped.index(choice)]  # remove it from the ungrouped

            self.groups.append(temp)  # append the current group to the groups
            temp = []  # reset temp for next iteration

        return self.groups