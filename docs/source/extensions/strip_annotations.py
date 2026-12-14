from sphinx.util.inspect import signature_from_str, stringify_signature

import inspect


__all__ = ['strip_annotations']


def strip_annotations(
    app,
    what: str,
    name: str,
    obj,
    options,
    signature,
    return_annotation
):
    if what not in {'function', 'method', 'class'}:
        return

    original_signature = _explicit_signature(signature, obj) or inspect.signature(obj)
    new_signature = original_signature.replace(
        return_annotation=inspect.Signature.empty,
        parameters=[
            param.replace(annotation=inspect.Parameter.empty)
            for param in original_signature.parameters.values()
            if param.name != 'self'
        ],
    )

    return stringify_signature(new_signature), None


def _explicit_signature(signature, obj):
    """Return the signature set in an autodoc directive, if any.

    The event handler cannot tell an explicit signature
    from the one autodoc derived from `obj`,
    so a signature whose parameters differ from those of `obj` is taken as explicit.
    """
    if not signature:
        return None
    try:
        given = signature_from_str(signature)
    except SyntaxError:
        return None
    if _parameter_names(given) == _parameter_names(inspect.signature(obj)):
        return None
    return given


def _parameter_names(signature):
    return [name for name in signature.parameters if name != 'self']
