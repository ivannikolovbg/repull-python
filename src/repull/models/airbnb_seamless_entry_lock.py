from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="AirbnbSeamlessEntryLock")



@_attrs_define
class AirbnbSeamlessEntryLock:
    """ The smart lock as Airbnb shows it to the guest. Airbnb uses one lock per listing.

        Attributes:
            brand (str): The lock brand (`Other` when unknown). Example: Schlage.
            model (None | str):  Example: Schlage Encode Smart WiFi Deadbolt.
            name (None | str):  Example: Front door.
            unlock_instruction (None | str): How the guest unlocks it with their code. Example: Press the Schlage button,
                then enter your code..
     """

    brand: str
    model: None | str
    name: None | str
    unlock_instruction: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        brand = self.brand

        model: None | str
        model = self.model

        name: None | str
        name = self.name

        unlock_instruction: None | str
        unlock_instruction = self.unlock_instruction


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "brand": brand,
            "model": model,
            "name": name,
            "unlockInstruction": unlock_instruction,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        brand = d.pop("brand")

        def _parse_model(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        model = _parse_model(d.pop("model"))


        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        def _parse_unlock_instruction(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        unlock_instruction = _parse_unlock_instruction(d.pop("unlockInstruction"))


        airbnb_seamless_entry_lock = cls(
            brand=brand,
            model=model,
            name=name,
            unlock_instruction=unlock_instruction,
        )


        airbnb_seamless_entry_lock.additional_properties = d
        return airbnb_seamless_entry_lock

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
