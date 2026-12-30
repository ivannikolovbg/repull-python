from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.reveal_card_body_show_item import RevealCardBodyShowItem
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="RevealCardBody")



@_attrs_define
class RevealCardBody:
    """ 
        Attributes:
            show (list[RevealCardBodyShowItem] | Unset): What the page shows. `card` = number, expiry, holder; `cvc` = the
                security code (shown once per card). Example: ['card', 'cvc'].
     """

    show: list[RevealCardBodyShowItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        show: list[str] | Unset = UNSET
        if not isinstance(self.show, Unset):
            show = []
            for show_item_data in self.show:
                show_item = show_item_data.value
                show.append(show_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if show is not UNSET:
            field_dict["show"] = show

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _show = d.pop("show", UNSET)
        show: list[RevealCardBodyShowItem] | Unset = UNSET
        if _show is not UNSET:
            show = []
            for show_item_data in _show:
                show_item = RevealCardBodyShowItem(show_item_data)



                show.append(show_item)


        reveal_card_body = cls(
            show=show,
        )


        reveal_card_body.additional_properties = d
        return reveal_card_body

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
