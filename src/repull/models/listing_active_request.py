from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="ListingActiveRequest")



@_attrs_define
class ListingActiveRequest:
    """ Send `active`, `unitCount`, or both.

        Attributes:
            active (bool | Unset): Target active state. `false` deactivates the listing and removes it from your billable
                listing count; `true` reactivates it. Free-tier workspaces are still subject to their listing cap.
            unit_count (int | Unset): Airbnb multi-unit: the identical units this listing sells. On a listing linked to
                Airbnb through a Full access connection, Repull sets the total on Airbnb, tags it with the Repull hotel id, and
                in the same step pushes the recount of the whole calendar window (units − bookings − units out of service;
                closed nights stay closed) to every channel in one batch, so nights holding reservations never reopen. After
                that every booking, change or cancellation sends the units left to Airbnb and Booking.com. Never turned on by
                Airbnb's or Booking.com's own counts. Refused with `422 airbnb_rejected` for an Airbnb `house` property type,
                `409 managed_by_pms` when a PMS owns the count, `403 listing_not_api_connected` without Full access. Example: 3.
     """

    active: bool | Unset = UNSET
    unit_count: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        active = self.active

        unit_count = self.unit_count


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if active is not UNSET:
            field_dict["active"] = active
        if unit_count is not UNSET:
            field_dict["unitCount"] = unit_count

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        active = d.pop("active", UNSET)

        unit_count = d.pop("unitCount", UNSET)

        listing_active_request = cls(
            active=active,
            unit_count=unit_count,
        )


        listing_active_request.additional_properties = d
        return listing_active_request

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
