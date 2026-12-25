from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="ImportNoticeImportsItemStagesItem")



@_attrs_define
class ImportNoticeImportsItemStagesItem:
    """ 
        Attributes:
            name (str):
            expected (int | None): `null` until the stage knows how many units it has.
            done (int):
            failed (int):
     """

    name: str
    expected: int | None
    done: int
    failed: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name = self.name

        expected: int | None
        expected = self.expected

        done = self.done

        failed = self.failed


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "name": name,
            "expected": expected,
            "done": done,
            "failed": failed,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        def _parse_expected(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        expected = _parse_expected(d.pop("expected"))


        done = d.pop("done")

        failed = d.pop("failed")

        import_notice_imports_item_stages_item = cls(
            name=name,
            expected=expected,
            done=done,
            failed=failed,
        )


        import_notice_imports_item_stages_item.additional_properties = d
        return import_notice_imports_item_stages_item

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
