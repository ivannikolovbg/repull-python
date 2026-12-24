from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_listing_markups_response_200_airbnb_item import GetListingMarkupsResponse200AirbnbItem
  from ..models.get_listing_markups_response_200_booking_item import GetListingMarkupsResponse200BookingItem
  from ..models.get_listing_markups_response_200_expedia_item import GetListingMarkupsResponse200ExpediaItem
  from ..models.get_listing_markups_response_200_vrbo_item import GetListingMarkupsResponse200VrboItem





T = TypeVar("T", bound="GetListingMarkupsResponse200")



@_attrs_define
class GetListingMarkupsResponse200:
    """ 
        Attributes:
            id (str | Unset): Repull listing id.
            currency (None | str | Unset): The listing's currency — what its calendar prices are in. Example: USD.
            airbnb (list[GetListingMarkupsResponse200AirbnbItem] | Unset):
            booking (list[GetListingMarkupsResponse200BookingItem] | Unset):
            vrbo (list[GetListingMarkupsResponse200VrboItem] | Unset):
            expedia (list[GetListingMarkupsResponse200ExpediaItem] | Unset): Expedia markups (Beta) — one per Expedia
                property, shared by every listing priced through it (like Booking.com).
     """

    id: str | Unset = UNSET
    currency: None | str | Unset = UNSET
    airbnb: list[GetListingMarkupsResponse200AirbnbItem] | Unset = UNSET
    booking: list[GetListingMarkupsResponse200BookingItem] | Unset = UNSET
    vrbo: list[GetListingMarkupsResponse200VrboItem] | Unset = UNSET
    expedia: list[GetListingMarkupsResponse200ExpediaItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_listing_markups_response_200_airbnb_item import GetListingMarkupsResponse200AirbnbItem
        from ..models.get_listing_markups_response_200_booking_item import GetListingMarkupsResponse200BookingItem
        from ..models.get_listing_markups_response_200_expedia_item import GetListingMarkupsResponse200ExpediaItem
        from ..models.get_listing_markups_response_200_vrbo_item import GetListingMarkupsResponse200VrboItem
        id = self.id

        currency: None | str | Unset
        if isinstance(self.currency, Unset):
            currency = UNSET
        else:
            currency = self.currency

        airbnb: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.airbnb, Unset):
            airbnb = []
            for airbnb_item_data in self.airbnb:
                airbnb_item = airbnb_item_data.to_dict()
                airbnb.append(airbnb_item)



        booking: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.booking, Unset):
            booking = []
            for booking_item_data in self.booking:
                booking_item = booking_item_data.to_dict()
                booking.append(booking_item)



        vrbo: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.vrbo, Unset):
            vrbo = []
            for vrbo_item_data in self.vrbo:
                vrbo_item = vrbo_item_data.to_dict()
                vrbo.append(vrbo_item)



        expedia: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.expedia, Unset):
            expedia = []
            for expedia_item_data in self.expedia:
                expedia_item = expedia_item_data.to_dict()
                expedia.append(expedia_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if currency is not UNSET:
            field_dict["currency"] = currency
        if airbnb is not UNSET:
            field_dict["airbnb"] = airbnb
        if booking is not UNSET:
            field_dict["booking"] = booking
        if vrbo is not UNSET:
            field_dict["vrbo"] = vrbo
        if expedia is not UNSET:
            field_dict["expedia"] = expedia

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_listing_markups_response_200_airbnb_item import GetListingMarkupsResponse200AirbnbItem
        from ..models.get_listing_markups_response_200_booking_item import GetListingMarkupsResponse200BookingItem
        from ..models.get_listing_markups_response_200_expedia_item import GetListingMarkupsResponse200ExpediaItem
        from ..models.get_listing_markups_response_200_vrbo_item import GetListingMarkupsResponse200VrboItem
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        def _parse_currency(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency = _parse_currency(d.pop("currency", UNSET))


        _airbnb = d.pop("airbnb", UNSET)
        airbnb: list[GetListingMarkupsResponse200AirbnbItem] | Unset = UNSET
        if _airbnb is not UNSET:
            airbnb = []
            for airbnb_item_data in _airbnb:
                airbnb_item = GetListingMarkupsResponse200AirbnbItem.from_dict(airbnb_item_data)



                airbnb.append(airbnb_item)


        _booking = d.pop("booking", UNSET)
        booking: list[GetListingMarkupsResponse200BookingItem] | Unset = UNSET
        if _booking is not UNSET:
            booking = []
            for booking_item_data in _booking:
                booking_item = GetListingMarkupsResponse200BookingItem.from_dict(booking_item_data)



                booking.append(booking_item)


        _vrbo = d.pop("vrbo", UNSET)
        vrbo: list[GetListingMarkupsResponse200VrboItem] | Unset = UNSET
        if _vrbo is not UNSET:
            vrbo = []
            for vrbo_item_data in _vrbo:
                vrbo_item = GetListingMarkupsResponse200VrboItem.from_dict(vrbo_item_data)



                vrbo.append(vrbo_item)


        _expedia = d.pop("expedia", UNSET)
        expedia: list[GetListingMarkupsResponse200ExpediaItem] | Unset = UNSET
        if _expedia is not UNSET:
            expedia = []
            for expedia_item_data in _expedia:
                expedia_item = GetListingMarkupsResponse200ExpediaItem.from_dict(expedia_item_data)



                expedia.append(expedia_item)


        get_listing_markups_response_200 = cls(
            id=id,
            currency=currency,
            airbnb=airbnb,
            booking=booking,
            vrbo=vrbo,
            expedia=expedia,
        )


        get_listing_markups_response_200.additional_properties = d
        return get_listing_markups_response_200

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
