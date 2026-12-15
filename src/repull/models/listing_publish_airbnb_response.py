from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.listing_publish_airbnb_response_channel import ListingPublishAirbnbResponseChannel
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.airbnb_publish_result import AirbnbPublishResult





T = TypeVar("T", bound="ListingPublishAirbnbResponse")



@_attrs_define
class ListingPublishAirbnbResponse:
    """ 
        Attributes:
            listing_id (str | Unset):
            channel (ListingPublishAirbnbResponseChannel | Unset):
            result (AirbnbPublishResult | Unset): A publish is not one call to Airbnb: it is up to eight independent ones
                (details, description, amenities, rooms, policies, photos, pricing, checkout_tasks), each of which can fail on
                its own. A PARTIAL publish is normal — what succeeded stays applied; there is no rollback.

                **Content landing and the listing being live are two different answers.** `published` is about content; `live`
                is about whether the listing takes bookings. Read both.
            airbnb_property_id (str | Unset): Only when the request sent `airbnbPropertyId`: the Airbnb multi-unit property
                the new room was created in.
            pricing_ready_after (datetime.datetime | None | Unset): Only for a room created in a property: from when Airbnb
                takes prices for it (24 hours after creation). Prices it refused before then are sent again automatically;
                `result.warnings` carries `pricing_deferred` when that happened.
            property_owned_left_out (list[str] | Unset): Only for a room created in a property: settings the listing had
                that belong to the property (e.g. `checkIn`, `cancellation`, `houseManual`) and were not pushed. Set them with
                `PUT /v1/channels/airbnb/properties/{id}`.
     """

    listing_id: str | Unset = UNSET
    channel: ListingPublishAirbnbResponseChannel | Unset = UNSET
    result: AirbnbPublishResult | Unset = UNSET
    airbnb_property_id: str | Unset = UNSET
    pricing_ready_after: datetime.datetime | None | Unset = UNSET
    property_owned_left_out: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.airbnb_publish_result import AirbnbPublishResult
        listing_id = self.listing_id

        channel: str | Unset = UNSET
        if not isinstance(self.channel, Unset):
            channel = self.channel.value


        result: dict[str, Any] | Unset = UNSET
        if not isinstance(self.result, Unset):
            result = self.result.to_dict()

        airbnb_property_id = self.airbnb_property_id

        pricing_ready_after: None | str | Unset
        if isinstance(self.pricing_ready_after, Unset):
            pricing_ready_after = UNSET
        elif isinstance(self.pricing_ready_after, datetime.datetime):
            pricing_ready_after = self.pricing_ready_after.isoformat()
        else:
            pricing_ready_after = self.pricing_ready_after

        property_owned_left_out: list[str] | Unset = UNSET
        if not isinstance(self.property_owned_left_out, Unset):
            property_owned_left_out = self.property_owned_left_out




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if listing_id is not UNSET:
            field_dict["listingId"] = listing_id
        if channel is not UNSET:
            field_dict["channel"] = channel
        if result is not UNSET:
            field_dict["result"] = result
        if airbnb_property_id is not UNSET:
            field_dict["airbnbPropertyId"] = airbnb_property_id
        if pricing_ready_after is not UNSET:
            field_dict["pricingReadyAfter"] = pricing_ready_after
        if property_owned_left_out is not UNSET:
            field_dict["propertyOwnedLeftOut"] = property_owned_left_out

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.airbnb_publish_result import AirbnbPublishResult
        d = dict(src_dict)
        listing_id = d.pop("listingId", UNSET)

        _channel = d.pop("channel", UNSET)
        channel: ListingPublishAirbnbResponseChannel | Unset
        if isinstance(_channel,  Unset):
            channel = UNSET
        else:
            channel = ListingPublishAirbnbResponseChannel(_channel)




        _result = d.pop("result", UNSET)
        result: AirbnbPublishResult | Unset
        if isinstance(_result,  Unset):
            result = UNSET
        else:
            result = AirbnbPublishResult.from_dict(_result)




        airbnb_property_id = d.pop("airbnbPropertyId", UNSET)

        def _parse_pricing_ready_after(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                pricing_ready_after_type_0 = isoparse(data)



                return pricing_ready_after_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        pricing_ready_after = _parse_pricing_ready_after(d.pop("pricingReadyAfter", UNSET))


        property_owned_left_out = cast(list[str], d.pop("propertyOwnedLeftOut", UNSET))


        listing_publish_airbnb_response = cls(
            listing_id=listing_id,
            channel=channel,
            result=result,
            airbnb_property_id=airbnb_property_id,
            pricing_ready_after=pricing_ready_after,
            property_owned_left_out=property_owned_left_out,
        )


        listing_publish_airbnb_response.additional_properties = d
        return listing_publish_airbnb_response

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
