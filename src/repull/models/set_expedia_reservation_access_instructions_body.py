from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="SetExpediaReservationAccessInstructionsBody")



@_attrs_define
class SetExpediaReservationAccessInstructionsBody:
    """ 
        Attributes:
            instructions (str):
            access_type (str | Unset):
            code (str | Unset):
            locale (str | Unset):
     """

    instructions: str
    access_type: str | Unset = UNSET
    code: str | Unset = UNSET
    locale: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        instructions = self.instructions

        access_type = self.access_type

        code = self.code

        locale = self.locale


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "instructions": instructions,
        })
        if access_type is not UNSET:
            field_dict["access_type"] = access_type
        if code is not UNSET:
            field_dict["code"] = code
        if locale is not UNSET:
            field_dict["locale"] = locale

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        instructions = d.pop("instructions")

        access_type = d.pop("access_type", UNSET)

        code = d.pop("code", UNSET)

        locale = d.pop("locale", UNSET)

        set_expedia_reservation_access_instructions_body = cls(
            instructions=instructions,
            access_type=access_type,
            code=code,
            locale=locale,
        )


        set_expedia_reservation_access_instructions_body.additional_properties = d
        return set_expedia_reservation_access_instructions_body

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
