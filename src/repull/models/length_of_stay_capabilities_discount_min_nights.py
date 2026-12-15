from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.length_of_stay_capabilities_discount_min_nights_airbnb import LengthOfStayCapabilitiesDiscountMinNightsAirbnb
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.length_of_stay_capabilities_discount_min_nights_booking import LengthOfStayCapabilitiesDiscountMinNightsBooking





T = TypeVar("T", bound="LengthOfStayCapabilitiesDiscountMinNights")



@_attrs_define
class LengthOfStayCapabilitiesDiscountMinNights:
    """ 
        Attributes:
            airbnb (LengthOfStayCapabilitiesDiscountMinNightsAirbnb | Unset):
            booking (LengthOfStayCapabilitiesDiscountMinNightsBooking | Unset):
            vrbo (list[int] | Unset):  Example: [7, 28].
     """

    airbnb: LengthOfStayCapabilitiesDiscountMinNightsAirbnb | Unset = UNSET
    booking: LengthOfStayCapabilitiesDiscountMinNightsBooking | Unset = UNSET
    vrbo: list[int] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.length_of_stay_capabilities_discount_min_nights_booking import LengthOfStayCapabilitiesDiscountMinNightsBooking
        airbnb: str | Unset = UNSET
        if not isinstance(self.airbnb, Unset):
            airbnb = self.airbnb.value


        booking: dict[str, Any] | Unset = UNSET
        if not isinstance(self.booking, Unset):
            booking = self.booking.to_dict()

        vrbo: list[int] | Unset = UNSET
        if not isinstance(self.vrbo, Unset):
            vrbo = self.vrbo




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if airbnb is not UNSET:
            field_dict["airbnb"] = airbnb
        if booking is not UNSET:
            field_dict["booking"] = booking
        if vrbo is not UNSET:
            field_dict["vrbo"] = vrbo

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.length_of_stay_capabilities_discount_min_nights_booking import LengthOfStayCapabilitiesDiscountMinNightsBooking
        d = dict(src_dict)
        _airbnb = d.pop("airbnb", UNSET)
        airbnb: LengthOfStayCapabilitiesDiscountMinNightsAirbnb | Unset
        if isinstance(_airbnb,  Unset):
            airbnb = UNSET
        else:
            airbnb = LengthOfStayCapabilitiesDiscountMinNightsAirbnb(_airbnb)




        _booking = d.pop("booking", UNSET)
        booking: LengthOfStayCapabilitiesDiscountMinNightsBooking | Unset
        if isinstance(_booking,  Unset):
            booking = UNSET
        else:
            booking = LengthOfStayCapabilitiesDiscountMinNightsBooking.from_dict(_booking)




        vrbo = cast(list[int], d.pop("vrbo", UNSET))


        length_of_stay_capabilities_discount_min_nights = cls(
            airbnb=airbnb,
            booking=booking,
            vrbo=vrbo,
        )


        length_of_stay_capabilities_discount_min_nights.additional_properties = d
        return length_of_stay_capabilities_discount_min_nights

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
