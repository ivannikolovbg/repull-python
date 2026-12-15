from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.length_of_stay_capabilities import LengthOfStayCapabilities





T = TypeVar("T", bound="ListingCapabilitiesPricing")



@_attrs_define
class ListingCapabilitiesPricing:
    """ 
        Attributes:
            length_of_stay (LengthOfStayCapabilities | Unset): Length-of-stay pricing for this listing. `discounts`: the
                channels `PUT /v1/listings/{id}/pricing/length-of-stay` writes to (the listing is connected there).
                `discountMinNights`: which tiers each channel takes — Airbnb any (2–90 nights), Booking.com up to 30 nights,
                Vrbo only 7 and 28. `prices`: whole-stay prices (`PUT /v1/listings/{id}/pricing/length-of-stay/prices`, beta) —
                `enabled` is false until your workspace is on the beta.
     """

    length_of_stay: LengthOfStayCapabilities | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.length_of_stay_capabilities import LengthOfStayCapabilities
        length_of_stay: dict[str, Any] | Unset = UNSET
        if not isinstance(self.length_of_stay, Unset):
            length_of_stay = self.length_of_stay.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if length_of_stay is not UNSET:
            field_dict["lengthOfStay"] = length_of_stay

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.length_of_stay_capabilities import LengthOfStayCapabilities
        d = dict(src_dict)
        _length_of_stay = d.pop("lengthOfStay", UNSET)
        length_of_stay: LengthOfStayCapabilities | Unset
        if isinstance(_length_of_stay,  Unset):
            length_of_stay = UNSET
        else:
            length_of_stay = LengthOfStayCapabilities.from_dict(_length_of_stay)




        listing_capabilities_pricing = cls(
            length_of_stay=length_of_stay,
        )


        listing_capabilities_pricing.additional_properties = d
        return listing_capabilities_pricing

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
