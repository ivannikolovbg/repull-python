from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.listing_content_update_request_checkin_guide_steps_item import ListingContentUpdateRequestCheckinGuideStepsItem





T = TypeVar("T", bound="ListingContentUpdateRequestCheckinGuide")



@_attrs_define
class ListingContentUpdateRequestCheckinGuide:
    """ The check-in guide for `locale`. `steps` is a FULL replacement: omit `checkinGuide` to leave it, send `steps: []` to
    clear the stored guide (an empty guide never clears Airbnb's). The next Airbnb publish edits Airbnb's steps in
    place, so a step keeps its photo there.

        Attributes:
            steps (list[ListingContentUpdateRequestCheckinGuideStepsItem]):
     """

    steps: list[ListingContentUpdateRequestCheckinGuideStepsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.listing_content_update_request_checkin_guide_steps_item import ListingContentUpdateRequestCheckinGuideStepsItem
        steps = []
        for steps_item_data in self.steps:
            steps_item = steps_item_data.to_dict()
            steps.append(steps_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "steps": steps,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.listing_content_update_request_checkin_guide_steps_item import ListingContentUpdateRequestCheckinGuideStepsItem
        d = dict(src_dict)
        steps = []
        _steps = d.pop("steps")
        for steps_item_data in (_steps):
            steps_item = ListingContentUpdateRequestCheckinGuideStepsItem.from_dict(steps_item_data)



            steps.append(steps_item)


        listing_content_update_request_checkin_guide = cls(
            steps=steps,
        )


        listing_content_update_request_checkin_guide.additional_properties = d
        return listing_content_update_request_checkin_guide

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
