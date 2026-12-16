from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ListingContentUpdateRequestPoliciesBookingType0")



@_attrs_define
class ListingContentUpdateRequestPoliciesBookingType0:
    """ Booking.com-only policy overrides, applied to every Booking.com property the listing is mapped to. Airbnb and the
    other channels keep following the fields above.

        Attributes:
            allows_pets (bool | None | Unset): `false` keeps pets — and the pet fee — off Booking.com while `allowsPets`
                stays true for Airbnb and the other channels. The next Booking.com publish sets the property to "pets not
                allowed" and removes any pet fee (`PETFEE`) from it. `true` allows pets on Booking.com only. `null` clears the
                override, so Booking.com follows `allowsPets` again.
     """

    allows_pets: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        allows_pets: bool | None | Unset
        if isinstance(self.allows_pets, Unset):
            allows_pets = UNSET
        else:
            allows_pets = self.allows_pets


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if allows_pets is not UNSET:
            field_dict["allowsPets"] = allows_pets

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_allows_pets(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        allows_pets = _parse_allows_pets(d.pop("allowsPets", UNSET))


        listing_content_update_request_policies_booking_type_0 = cls(
            allows_pets=allows_pets,
        )


        listing_content_update_request_policies_booking_type_0.additional_properties = d
        return listing_content_update_request_policies_booking_type_0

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
