# Source - https://stackoverflow.com/a/63449487
# Posted by DarrylG, modified by community. See post 'Timeline' for change history
# Retrieved 2026-04-09, License - CC BY-SA 4.0

import inspect

def is_mod_function(mod, func, strict: bool = False) -> bool:
    ' checks that func is a function defined in module mod '
    if strict:
        return inspect.isfunction(func) and inspect.getmodule(func) == mod
    return inspect.isfunction(func) and mod.__name__ in inspect.getmodule(func).__name__  # type: ignore

def list_functions(mod) -> list[str]:
    ' list of functions defined in module mod '
    return [func.__name__ for func in mod.__dict__.values() 
            if is_mod_function(mod, func)]