"""Test YAML inventory group resolution."""

from pathlib import Path

from nornir_utils.plugins.inventory.yaml_inventory import YAMLInventory


def test_yaml_inventory_resolves_parent_groups(tmp_path: Path) -> None:
    """Resolve forward references and keep host parent order."""
    hosts = tmp_path / "hosts.yaml"
    groups = tmp_path / "groups.yaml"
    hosts.write_text("leaf: {groups: [child, parent]}\nstandalone: {}\n", encoding="utf-8")
    groups.write_text(
        "child: {groups: [parent]}\nparent: {data: {region: west}}\n", encoding="utf-8"
    )

    inventory = YAMLInventory(str(hosts), str(groups), str(tmp_path / "defaults.yaml")).load()

    child = inventory.groups["child"]
    parent = inventory.groups["parent"]
    assert list(inventory.hosts["leaf"].groups) == [child, parent]
    assert list(child.groups) == [parent]
    assert child["region"] == "west"
    assert not inventory.hosts["standalone"].groups
