from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.expedia_property_calendar_access_managed_by import ExpediaPropertyCalendarAccessManagedBy
from dateutil.parser import isoparse
from typing import cast
import datetime






T = TypeVar("T", bound="ExpediaPropertyCalendarAccess")



@_attrs_define
class ExpediaPropertyCalendarAccess:
    """ Whether another channel manager holds one Expedia property's Availability and Rates. Expedia reports it per
    property, so one property can sync with Repull while the account's other properties stay on another channel manager.
    Repull asks when the account connects and once a day. While `managedBy` is set, calendar sync is off for that
    property's units and turning it on returns `409 calendar_managed_elsewhere`; bookings and messages keep working. A
    property Expedia has not answered for yet (`checkedAt: null`) shows its account's state.

        Attributes:
            managed_by (ExpediaPropertyCalendarAccessManagedBy): `integrated_software`: Expedia says another channel manager
                holds this property's Availability and Rates. `null`: Repull may manage them.
            detected_at (datetime.datetime | None): When `managedBy` was first seen. `null` when not managed.
            checked_at (datetime.datetime | None): When Expedia last answered for this property. `null` until the first
                answer; the property then shows its account's state.
            provider (None | str): The channel manager Expedia named for this property, while `managedBy` is set. `null`
                otherwise, or when Expedia named none.
            docs_url (str):  Example: https://repull.dev/docs/channels/expedia/calendar-managed-elsewhere.
     """

    managed_by: ExpediaPropertyCalendarAccessManagedBy
    detected_at: datetime.datetime | None
    checked_at: datetime.datetime | None
    provider: None | str
    docs_url: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        managed_by = self.managed_by.value

        detected_at: None | str
        if isinstance(self.detected_at, datetime.datetime):
            detected_at = self.detected_at.isoformat()
        else:
            detected_at = self.detected_at

        checked_at: None | str
        if isinstance(self.checked_at, datetime.datetime):
            checked_at = self.checked_at.isoformat()
        else:
            checked_at = self.checked_at

        provider: None | str
        provider = self.provider

        docs_url = self.docs_url


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "managedBy": managed_by,
            "detectedAt": detected_at,
            "checkedAt": checked_at,
            "provider": provider,
            "docsUrl": docs_url,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        managed_by = ExpediaPropertyCalendarAccessManagedBy(d.pop("managedBy"))




        def _parse_detected_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                detected_at_type_0 = isoparse(data)



                return detected_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        detected_at = _parse_detected_at(d.pop("detectedAt"))


        def _parse_checked_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                checked_at_type_0 = isoparse(data)



                return checked_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        checked_at = _parse_checked_at(d.pop("checkedAt"))


        def _parse_provider(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        provider = _parse_provider(d.pop("provider"))


        docs_url = d.pop("docsUrl")

        expedia_property_calendar_access = cls(
            managed_by=managed_by,
            detected_at=detected_at,
            checked_at=checked_at,
            provider=provider,
            docs_url=docs_url,
        )


        expedia_property_calendar_access.additional_properties = d
        return expedia_property_calendar_access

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
