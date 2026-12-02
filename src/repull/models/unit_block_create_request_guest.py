from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="UnitBlockCreateRequestGuest")



@_attrs_define
class UnitBlockCreateRequestGuest:
    """ `hold` only (required). Cloudbeds requires `email` and `phone`.

        Attributes:
            last_name (str):
            first_name (str | Unset):
            email (str | Unset):
            phone (str | Unset):
     """

    last_name: str
    first_name: str | Unset = UNSET
    email: str | Unset = UNSET
    phone: str | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        last_name = self.last_name

        first_name = self.first_name

        email = self.email

        phone = self.phone


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "lastName": last_name,
        })
        if first_name is not UNSET:
            field_dict["firstName"] = first_name
        if email is not UNSET:
            field_dict["email"] = email
        if phone is not UNSET:
            field_dict["phone"] = phone

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        last_name = d.pop("lastName")

        first_name = d.pop("firstName", UNSET)

        email = d.pop("email", UNSET)

        phone = d.pop("phone", UNSET)

        unit_block_create_request_guest = cls(
            last_name=last_name,
            first_name=first_name,
            email=email,
            phone=phone,
        )

        return unit_block_create_request_guest

