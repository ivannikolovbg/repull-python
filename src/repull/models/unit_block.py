from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.unit_block_type import UnitBlockType
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.unit_block_guest_type_0 import UnitBlockGuestType0
  from ..models.unit_block_units_item import UnitBlockUnitsItem





T = TypeVar("T", bound="UnitBlock")



@_attrs_define
class UnitBlock:
    """ Units out of sale for a date range, in one property.

        Attributes:
            id (str | Unset): The PMS's block id. Example: 17961907985432547.
            type_ (UnitBlockType | Unset): `blocked` — out of sale (owner stay, event); `out_of_service` — maintenance;
                `hold` — kept for `guest` until `expiresAt`. Null when the PMS did not say.
            start_date (datetime.date | Unset): First blocked night.
            end_date (datetime.date | Unset): The day after the last blocked night (exclusive).
            reason (None | str | Unset):
            units (list[UnitBlockUnitsItem] | Unset):
            guest (None | UnitBlockGuestType0 | Unset): A `hold`'s guest.
            hold_hours (int | None | Unset):
            expires_at (datetime.datetime | None | Unset): When a `hold` lapses (known for holds made through the API).
            provider (str | Unset):  Example: cloudbeds.
            created_at (datetime.datetime | None | Unset):
            updated_at (datetime.datetime | None | Unset):
     """

    id: str | Unset = UNSET
    type_: UnitBlockType | Unset = UNSET
    start_date: datetime.date | Unset = UNSET
    end_date: datetime.date | Unset = UNSET
    reason: None | str | Unset = UNSET
    units: list[UnitBlockUnitsItem] | Unset = UNSET
    guest: None | UnitBlockGuestType0 | Unset = UNSET
    hold_hours: int | None | Unset = UNSET
    expires_at: datetime.datetime | None | Unset = UNSET
    provider: str | Unset = UNSET
    created_at: datetime.datetime | None | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.unit_block_guest_type_0 import UnitBlockGuestType0
        from ..models.unit_block_units_item import UnitBlockUnitsItem
        id = self.id

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value


        start_date: str | Unset = UNSET
        if not isinstance(self.start_date, Unset):
            start_date = self.start_date.isoformat()

        end_date: str | Unset = UNSET
        if not isinstance(self.end_date, Unset):
            end_date = self.end_date.isoformat()

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        units: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.units, Unset):
            units = []
            for units_item_data in self.units:
                units_item = units_item_data.to_dict()
                units.append(units_item)



        guest: dict[str, Any] | None | Unset
        if isinstance(self.guest, Unset):
            guest = UNSET
        elif isinstance(self.guest, UnitBlockGuestType0):
            guest = self.guest.to_dict()
        else:
            guest = self.guest

        hold_hours: int | None | Unset
        if isinstance(self.hold_hours, Unset):
            hold_hours = UNSET
        else:
            hold_hours = self.hold_hours

        expires_at: None | str | Unset
        if isinstance(self.expires_at, Unset):
            expires_at = UNSET
        elif isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        provider = self.provider

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        elif isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if type_ is not UNSET:
            field_dict["type"] = type_
        if start_date is not UNSET:
            field_dict["startDate"] = start_date
        if end_date is not UNSET:
            field_dict["endDate"] = end_date
        if reason is not UNSET:
            field_dict["reason"] = reason
        if units is not UNSET:
            field_dict["units"] = units
        if guest is not UNSET:
            field_dict["guest"] = guest
        if hold_hours is not UNSET:
            field_dict["holdHours"] = hold_hours
        if expires_at is not UNSET:
            field_dict["expiresAt"] = expires_at
        if provider is not UNSET:
            field_dict["provider"] = provider
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.unit_block_guest_type_0 import UnitBlockGuestType0
        from ..models.unit_block_units_item import UnitBlockUnitsItem
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: UnitBlockType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = UnitBlockType(_type_)




        _start_date = d.pop("startDate", UNSET)
        start_date: datetime.date | Unset
        if isinstance(_start_date,  Unset):
            start_date = UNSET
        else:
            start_date = isoparse(_start_date).date()




        _end_date = d.pop("endDate", UNSET)
        end_date: datetime.date | Unset
        if isinstance(_end_date,  Unset):
            end_date = UNSET
        else:
            end_date = isoparse(_end_date).date()




        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))


        _units = d.pop("units", UNSET)
        units: list[UnitBlockUnitsItem] | Unset = UNSET
        if _units is not UNSET:
            units = []
            for units_item_data in _units:
                units_item = UnitBlockUnitsItem.from_dict(units_item_data)



                units.append(units_item)


        def _parse_guest(data: object) -> None | UnitBlockGuestType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                guest_type_0 = UnitBlockGuestType0.from_dict(data)



                return guest_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UnitBlockGuestType0 | Unset, data)

        guest = _parse_guest(d.pop("guest", UNSET))


        def _parse_hold_hours(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        hold_hours = _parse_hold_hours(d.pop("holdHours", UNSET))


        def _parse_expires_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_type_0 = isoparse(data)



                return expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        expires_at = _parse_expires_at(d.pop("expiresAt", UNSET))


        provider = d.pop("provider", UNSET)

        def _parse_created_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = isoparse(data)



                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        created_at = _parse_created_at(d.pop("createdAt", UNSET))


        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = isoparse(data)



                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updatedAt", UNSET))


        unit_block = cls(
            id=id,
            type_=type_,
            start_date=start_date,
            end_date=end_date,
            reason=reason,
            units=units,
            guest=guest,
            hold_hours=hold_hours,
            expires_at=expires_at,
            provider=provider,
            created_at=created_at,
            updated_at=updated_at,
        )


        unit_block.additional_properties = d
        return unit_block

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
