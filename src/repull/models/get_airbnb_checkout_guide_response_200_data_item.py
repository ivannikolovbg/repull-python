from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="GetAirbnbCheckoutGuideResponse200DataItem")



@_attrs_define
class GetAirbnbCheckoutGuideResponse200DataItem:
    """ 
        Attributes:
            listing_airbnb_id (str): Repull's id for the listing's Airbnb connection. Example: 98799.
            task_type (str): The task, lower-case: gather towels, throw trash, turn things off, lock up, return keys, or
                additional requests (the free-text request). Same values as `checkoutTasks[].taskType` on `PUT
                /v1/listings/{id}/content`. Airbnb may add types: handle unknown values. Example: return_keys.
            instructions (None | str): The host's note for this task, as guests see it. `null` when the task has no note.
                Example: Please return the keys to the key box..
     """

    listing_airbnb_id: str
    task_type: str
    instructions: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        listing_airbnb_id = self.listing_airbnb_id

        task_type = self.task_type

        instructions: None | str
        instructions = self.instructions


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "listingAirbnbId": listing_airbnb_id,
            "taskType": task_type,
            "instructions": instructions,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        listing_airbnb_id = d.pop("listingAirbnbId")

        task_type = d.pop("taskType")

        def _parse_instructions(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        instructions = _parse_instructions(d.pop("instructions"))


        get_airbnb_checkout_guide_response_200_data_item = cls(
            listing_airbnb_id=listing_airbnb_id,
            task_type=task_type,
            instructions=instructions,
        )


        get_airbnb_checkout_guide_response_200_data_item.additional_properties = d
        return get_airbnb_checkout_guide_response_200_data_item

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
