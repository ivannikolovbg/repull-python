from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="UpdateAirbnbPropertyBodyLocationAddress")



@_attrs_define
class UpdateAirbnbPropertyBodyLocationAddress:
    """ 
        Attributes:
            street (str | Unset):
            apt (str | Unset):
            city (str | Unset):
            state (str | Unset):
            postal_code (str | Unset):
            country_code (str | Unset):
     """

    street: str | Unset = UNSET
    apt: str | Unset = UNSET
    city: str | Unset = UNSET
    state: str | Unset = UNSET
    postal_code: str | Unset = UNSET
    country_code: str | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        street = self.street

        apt = self.apt

        city = self.city

        state = self.state

        postal_code = self.postal_code

        country_code = self.country_code


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if street is not UNSET:
            field_dict["street"] = street
        if apt is not UNSET:
            field_dict["apt"] = apt
        if city is not UNSET:
            field_dict["city"] = city
        if state is not UNSET:
            field_dict["state"] = state
        if postal_code is not UNSET:
            field_dict["postalCode"] = postal_code
        if country_code is not UNSET:
            field_dict["countryCode"] = country_code

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        street = d.pop("street", UNSET)

        apt = d.pop("apt", UNSET)

        city = d.pop("city", UNSET)

        state = d.pop("state", UNSET)

        postal_code = d.pop("postalCode", UNSET)

        country_code = d.pop("countryCode", UNSET)

        update_airbnb_property_body_location_address = cls(
            street=street,
            apt=apt,
            city=city,
            state=state,
            postal_code=postal_code,
            country_code=country_code,
        )

        return update_airbnb_property_body_location_address

