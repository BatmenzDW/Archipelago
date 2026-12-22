
from . import constants
from .options import GoalType

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .world import BluePrinceWorld

def is_at_least_goal(goal: str, world: "BluePrinceWorld") -> bool:
    return world.options.goal_type.value >= constants.GOALS.index(goal)

def meets_options_requirement(requirement: callable, world: "BluePrinceWorld") -> bool:
    if requirement is None:
        return True
    if not callable(requirement):
        raise ValueError("Requirement must be callable")
    return requirement(world)

def is_sanctums_shuffled(world: "BluePrinceWorld") -> bool:
    return world.options.sanctums_shuffled

def is_sanctums_progressive(world: "BluePrinceWorld") -> bool:
    return not world.options.sanctums_shuffled

def is_trophy_sanity(world: "BluePrinceWorld") -> bool:
    return world.options.trophy_sanity