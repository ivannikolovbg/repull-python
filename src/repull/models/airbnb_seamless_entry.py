from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.airbnb_seamless_entry_status import AirbnbSeamlessEntryStatus
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.airbnb_seamless_entry_blocker import AirbnbSeamlessEntryBlocker
  from ..models.airbnb_seamless_entry_lock import AirbnbSeamlessEntryLock





T = TypeVar("T", bound="AirbnbSeamlessEntry")



@_attrs_define
class AirbnbSeamlessEntry:
    """ 
        Attributes:
            listing_id (str):  Example: 12345.
            airbnb_listing_id (None | str):  Example: 1234567890123456789.
            enabled (bool): Whether Seamless Entry is turned on for the listing.
            status (AirbnbSeamlessEntryStatus): `synced`: Airbnb has the lock setup and each stay's access window is sent to
                Airbnb. `disconnected`: the host removed the lock from Seamless Entry on Airbnb
                (`airbnb.seamless_entry.disconnected`); turn it on again to reconnect. `not_enabled`: Airbnb has not enabled
                Seamless Entry for this Airbnb account. `error`: the last setup failed; `lastError` says why. `disabled`: turned
                off.
            lock_preview (AirbnbSeamlessEntryLock | None): The lock Repull sends (or would send) to Airbnb. `null` when no
                smart lock is connected to the listing.
            backup_entry_instruction (None | str): How the guest gets in when the smart lock does not work. Airbnb requires
                it and shows it to the guest only then.
            blockers (list[AirbnbSeamlessEntryBlocker]): What stops it from being turned on right now. Empty when nothing
                does.
            last_error (None | str): Why the last setup failed, or why it was disconnected.
            synced_at (datetime.datetime | None): When Airbnb last accepted the lock setup.
            disabled_at (datetime.datetime | None):
     """

    listing_id: str
    airbnb_listing_id: None | str
    enabled: bool
    status: AirbnbSeamlessEntryStatus
    lock_preview: AirbnbSeamlessEntryLock | None
    backup_entry_instruction: None | str
    blockers: list[AirbnbSeamlessEntryBlocker]
    last_error: None | str
    synced_at: datetime.datetime | None
    disabled_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.airbnb_seamless_entry_blocker import AirbnbSeamlessEntryBlocker
        from ..models.airbnb_seamless_entry_lock import AirbnbSeamlessEntryLock
        listing_id = self.listing_id

        airbnb_listing_id: None | str
        airbnb_listing_id = self.airbnb_listing_id

        enabled = self.enabled

        status = self.status.value

        lock_preview: dict[str, Any] | None
        if isinstance(self.lock_preview, AirbnbSeamlessEntryLock):
            lock_preview = self.lock_preview.to_dict()
        else:
            lock_preview = self.lock_preview

        backup_entry_instruction: None | str
        backup_entry_instruction = self.backup_entry_instruction

        blockers = []
        for blockers_item_data in self.blockers:
            blockers_item = blockers_item_data.to_dict()
            blockers.append(blockers_item)



        last_error: None | str
        last_error = self.last_error

        synced_at: None | str
        if isinstance(self.synced_at, datetime.datetime):
            synced_at = self.synced_at.isoformat()
        else:
            synced_at = self.synced_at

        disabled_at: None | str
        if isinstance(self.disabled_at, datetime.datetime):
            disabled_at = self.disabled_at.isoformat()
        else:
            disabled_at = self.disabled_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "listingId": listing_id,
            "airbnbListingId": airbnb_listing_id,
            "enabled": enabled,
            "status": status,
            "lockPreview": lock_preview,
            "backupEntryInstruction": backup_entry_instruction,
            "blockers": blockers,
            "lastError": last_error,
            "syncedAt": synced_at,
            "disabledAt": disabled_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.airbnb_seamless_entry_blocker import AirbnbSeamlessEntryBlocker
        from ..models.airbnb_seamless_entry_lock import AirbnbSeamlessEntryLock
        d = dict(src_dict)
        listing_id = d.pop("listingId")

        def _parse_airbnb_listing_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        airbnb_listing_id = _parse_airbnb_listing_id(d.pop("airbnbListingId"))


        enabled = d.pop("enabled")

        status = AirbnbSeamlessEntryStatus(d.pop("status"))




        def _parse_lock_preview(data: object) -> AirbnbSeamlessEntryLock | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                lock_preview_type_1 = AirbnbSeamlessEntryLock.from_dict(data)



                return lock_preview_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AirbnbSeamlessEntryLock | None, data)

        lock_preview = _parse_lock_preview(d.pop("lockPreview"))


        def _parse_backup_entry_instruction(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        backup_entry_instruction = _parse_backup_entry_instruction(d.pop("backupEntryInstruction"))


        blockers = []
        _blockers = d.pop("blockers")
        for blockers_item_data in (_blockers):
            blockers_item = AirbnbSeamlessEntryBlocker.from_dict(blockers_item_data)



            blockers.append(blockers_item)


        def _parse_last_error(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        last_error = _parse_last_error(d.pop("lastError"))


        def _parse_synced_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                synced_at_type_0 = isoparse(data)



                return synced_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        synced_at = _parse_synced_at(d.pop("syncedAt"))


        def _parse_disabled_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                disabled_at_type_0 = isoparse(data)



                return disabled_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        disabled_at = _parse_disabled_at(d.pop("disabledAt"))


        airbnb_seamless_entry = cls(
            listing_id=listing_id,
            airbnb_listing_id=airbnb_listing_id,
            enabled=enabled,
            status=status,
            lock_preview=lock_preview,
            backup_entry_instruction=backup_entry_instruction,
            blockers=blockers,
            last_error=last_error,
            synced_at=synced_at,
            disabled_at=disabled_at,
        )


        airbnb_seamless_entry.additional_properties = d
        return airbnb_seamless_entry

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
