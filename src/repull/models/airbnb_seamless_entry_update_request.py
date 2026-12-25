from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="AirbnbSeamlessEntryUpdateRequest")



@_attrs_define
class AirbnbSeamlessEntryUpdateRequest:
    """ At least one field. When both are sent, the backup instruction is saved first, then Seamless Entry is turned on or
    off.

        Example:
            {'enabled': True, 'backupEntryInstruction': 'If the lock does not open, call us on the number in your booking
                and we will let you in.'}

        Attributes:
            enabled (bool | Unset): `true`: send the lock setup to Airbnb (and read it back). `false`: remove it on Airbnb.
            backup_entry_instruction (None | str | Unset): How the guest gets in when the smart lock does not work. An empty
                string or `null` clears the listing's own instruction (the workspace default, if any, is used). When Seamless
                Entry is on, the new instruction is sent to Airbnb right after.
     """

    enabled: bool | Unset = UNSET
    backup_entry_instruction: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        backup_entry_instruction: None | str | Unset
        if isinstance(self.backup_entry_instruction, Unset):
            backup_entry_instruction = UNSET
        else:
            backup_entry_instruction = self.backup_entry_instruction


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if backup_entry_instruction is not UNSET:
            field_dict["backupEntryInstruction"] = backup_entry_instruction

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enabled = d.pop("enabled", UNSET)

        def _parse_backup_entry_instruction(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        backup_entry_instruction = _parse_backup_entry_instruction(d.pop("backupEntryInstruction", UNSET))


        airbnb_seamless_entry_update_request = cls(
            enabled=enabled,
            backup_entry_instruction=backup_entry_instruction,
        )


        airbnb_seamless_entry_update_request.additional_properties = d
        return airbnb_seamless_entry_update_request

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
