from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="ListingPublishAirbnbRequest")



@_attrs_define
class ListingPublishAirbnbRequest:
    """ Pass either `airbnbConnectionId` (update an already-mapped listing) or `hostId` (create a brand-new Airbnb listing
    under that host). Add `airbnbPropertyId` to create it as a room inside an Airbnb multi-unit property.

        Attributes:
            airbnb_connection_id (str | Unset): Existing Airbnb connection row id
            host_id (str | Unset): Airbnb host id (required for first-time creates)
            force (bool | Unset): Re-push every section, ignoring dirty-fields tracking Default: False.
            airbnb_property_id (str | Unset): Create the listing as a ROOM inside this Airbnb multi-unit property (a string:
                property ids are 19 digits). The property's account is used, so `hostId` may be left out. The room takes the
                property's address, check-in/out, house rules, Instant Book and cancellation: they are not pushed, and
                `propertyOwnedLeftOut` names any the listing had. A new room can refuse prices for up to 24 hours
                (`pricingReadyAfter`); Repull sends them again after that. Cannot be combined with `airbnbConnectionId`. Errors:
                `409 airbnb_property_full`, `422 airbnb_host_mismatch`. See https://repull.dev/docs/channels/airbnb/properties
                Example: 1516536547027629608.
     """

    airbnb_connection_id: str | Unset = UNSET
    host_id: str | Unset = UNSET
    force: bool | Unset = False
    airbnb_property_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        airbnb_connection_id = self.airbnb_connection_id

        host_id = self.host_id

        force = self.force

        airbnb_property_id = self.airbnb_property_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if airbnb_connection_id is not UNSET:
            field_dict["airbnbConnectionId"] = airbnb_connection_id
        if host_id is not UNSET:
            field_dict["hostId"] = host_id
        if force is not UNSET:
            field_dict["force"] = force
        if airbnb_property_id is not UNSET:
            field_dict["airbnbPropertyId"] = airbnb_property_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        airbnb_connection_id = d.pop("airbnbConnectionId", UNSET)

        host_id = d.pop("hostId", UNSET)

        force = d.pop("force", UNSET)

        airbnb_property_id = d.pop("airbnbPropertyId", UNSET)

        listing_publish_airbnb_request = cls(
            airbnb_connection_id=airbnb_connection_id,
            host_id=host_id,
            force=force,
            airbnb_property_id=airbnb_property_id,
        )


        listing_publish_airbnb_request.additional_properties = d
        return listing_publish_airbnb_request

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
