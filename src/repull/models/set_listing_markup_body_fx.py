from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="SetListingMarkupBodyFx")



@_attrs_define
class SetListingMarkupBodyFx:
    """ FX conversion for this listing on this channel: `{ "enabled": true, "markupPct": 2 }`. `markupPct` 0-20; omitted,
    the stored value is kept (0 the first time).

        Attributes:
            enabled (bool):
            markup_pct (float | Unset):
     """

    enabled: bool
    markup_pct: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        markup_pct = self.markup_pct


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "enabled": enabled,
        })
        if markup_pct is not UNSET:
            field_dict["markupPct"] = markup_pct

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enabled = d.pop("enabled")

        markup_pct = d.pop("markupPct", UNSET)

        set_listing_markup_body_fx = cls(
            enabled=enabled,
            markup_pct=markup_pct,
        )


        set_listing_markup_body_fx.additional_properties = d
        return set_listing_markup_body_fx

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
