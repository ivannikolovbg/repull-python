from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.expedia_property_calendar_access import ExpediaPropertyCalendarAccess





T = TypeVar("T", bound="AccountCalendarAccessChangedPayloadPropertiesItem")



@_attrs_define
class AccountCalendarAccessChangedPayloadPropertiesItem:
    """ 
        Attributes:
            property_id (str): The Expedia property ID (`propertyId` on `GET /v1/channels/expedia/properties`).
            calendar (ExpediaPropertyCalendarAccess): Whether another channel manager holds one Expedia property's
                Availability and Rates. Expedia reports it per property, so one property can sync with Repull while the
                account's other properties stay on another channel manager. Repull asks when the account connects and once a
                day. While `managedBy` is set, calendar sync is off for that property's units and turning it on returns `409
                calendar_managed_elsewhere`; bookings and messages keep working. A property Expedia has not answered for yet
                (`checkedAt: null`) shows its account's state.
     """

    property_id: str
    calendar: ExpediaPropertyCalendarAccess
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.expedia_property_calendar_access import ExpediaPropertyCalendarAccess
        property_id = self.property_id

        calendar = self.calendar.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "propertyId": property_id,
            "calendar": calendar,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.expedia_property_calendar_access import ExpediaPropertyCalendarAccess
        d = dict(src_dict)
        property_id = d.pop("propertyId")

        calendar = ExpediaPropertyCalendarAccess.from_dict(d.pop("calendar"))




        account_calendar_access_changed_payload_properties_item = cls(
            property_id=property_id,
            calendar=calendar,
        )


        account_calendar_access_changed_payload_properties_item.additional_properties = d
        return account_calendar_access_changed_payload_properties_item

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
