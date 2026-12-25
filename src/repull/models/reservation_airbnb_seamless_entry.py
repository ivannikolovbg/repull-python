from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.reservation_airbnb_seamless_entry_status import ReservationAirbnbSeamlessEntryStatus
from dateutil.parser import isoparse
from typing import cast
import datetime






T = TypeVar("T", bound="ReservationAirbnbSeamlessEntry")



@_attrs_define
class ReservationAirbnbSeamlessEntry:
    """ What Repull sent Airbnb for one stay under Seamless Entry. Never contains a code.

        Attributes:
            status (ReservationAirbnbSeamlessEntryStatus): `pending`: nothing sent yet (the lock has not assigned the code).
                `sent`: Airbnb has the access window and shows the guest their code. `failed`: the last send failed; Repull
                retries. `ended`: the access window was closed (cancellation or code removed).
            access_start (datetime.datetime | None): When the guest's code starts working.
            access_end (datetime.datetime | None): When the guest's code stops working.
            backup_activated (bool): `true` when Airbnb asked for the stay's backup code (the guest's code did not work) and
                Repull gave it.
            pushed_at (datetime.datetime | None): When Repull last sent the stay to Airbnb.
     """

    status: ReservationAirbnbSeamlessEntryStatus
    access_start: datetime.datetime | None
    access_end: datetime.datetime | None
    backup_activated: bool
    pushed_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        status = self.status.value

        access_start: None | str
        if isinstance(self.access_start, datetime.datetime):
            access_start = self.access_start.isoformat()
        else:
            access_start = self.access_start

        access_end: None | str
        if isinstance(self.access_end, datetime.datetime):
            access_end = self.access_end.isoformat()
        else:
            access_end = self.access_end

        backup_activated = self.backup_activated

        pushed_at: None | str
        if isinstance(self.pushed_at, datetime.datetime):
            pushed_at = self.pushed_at.isoformat()
        else:
            pushed_at = self.pushed_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "status": status,
            "accessStart": access_start,
            "accessEnd": access_end,
            "backupActivated": backup_activated,
            "pushedAt": pushed_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = ReservationAirbnbSeamlessEntryStatus(d.pop("status"))




        def _parse_access_start(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                access_start_type_0 = isoparse(data)



                return access_start_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        access_start = _parse_access_start(d.pop("accessStart"))


        def _parse_access_end(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                access_end_type_0 = isoparse(data)



                return access_end_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        access_end = _parse_access_end(d.pop("accessEnd"))


        backup_activated = d.pop("backupActivated")

        def _parse_pushed_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                pushed_at_type_0 = isoparse(data)



                return pushed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        pushed_at = _parse_pushed_at(d.pop("pushedAt"))


        reservation_airbnb_seamless_entry = cls(
            status=status,
            access_start=access_start,
            access_end=access_end,
            backup_activated=backup_activated,
            pushed_at=pushed_at,
        )


        reservation_airbnb_seamless_entry.additional_properties = d
        return reservation_airbnb_seamless_entry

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
