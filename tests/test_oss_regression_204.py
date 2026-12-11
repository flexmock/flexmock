"""Exercise identity matching when a mocked call receives a class object."""

import flexmock as flexmock_module


class _Product:
    """A class that can be passed to the factory."""


class _Factory:
    """Provide a real method for the partial mock."""

    @staticmethod
    def create(product: type[_Product] | _Product, name: str) -> str:
        """Return the original result."""
        return f"{product} {name}"


def test_match_class_object_by_identity() -> None:
    """A class object and its instances can use separate expectations."""
    # On the original implementation, the bare class also matches its instances.
    arg_is = getattr(flexmock_module, "ArgIs", lambda value: value)
    mock = flexmock_module.flexmock(_Factory)
    mock.should_receive("create").and_return("fallback")
    mock.should_receive("create").with_args(arg_is(_Product), str).and_return("class")

    assert _Factory.create(_Product, "item") == "class"
    assert _Factory.create(_Product(), "item") == "fallback"
