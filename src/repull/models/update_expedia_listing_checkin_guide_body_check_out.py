from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_expedia_listing_checkin_guide_body_check_out_tasks import UpdateExpediaListingCheckinGuideBodyCheckOutTasks





T = TypeVar("T", bound="UpdateExpediaListingCheckinGuideBodyCheckOut")



@_attrs_define
class UpdateExpediaListingCheckinGuideBodyCheckOut:
    """ 
        Attributes:
            tasks (UpdateExpediaListingCheckinGuideBodyCheckOutTasks | Unset):
            instructions (list[str] | Unset):
     """

    tasks: UpdateExpediaListingCheckinGuideBodyCheckOutTasks | Unset = UNSET
    instructions: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_expedia_listing_checkin_guide_body_check_out_tasks import UpdateExpediaListingCheckinGuideBodyCheckOutTasks
        tasks: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tasks, Unset):
            tasks = self.tasks.to_dict()

        instructions: list[str] | Unset = UNSET
        if not isinstance(self.instructions, Unset):
            instructions = self.instructions




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if tasks is not UNSET:
            field_dict["tasks"] = tasks
        if instructions is not UNSET:
            field_dict["instructions"] = instructions

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_expedia_listing_checkin_guide_body_check_out_tasks import UpdateExpediaListingCheckinGuideBodyCheckOutTasks
        d = dict(src_dict)
        _tasks = d.pop("tasks", UNSET)
        tasks: UpdateExpediaListingCheckinGuideBodyCheckOutTasks | Unset
        if isinstance(_tasks,  Unset):
            tasks = UNSET
        else:
            tasks = UpdateExpediaListingCheckinGuideBodyCheckOutTasks.from_dict(_tasks)




        instructions = cast(list[str], d.pop("instructions", UNSET))


        update_expedia_listing_checkin_guide_body_check_out = cls(
            tasks=tasks,
            instructions=instructions,
        )


        update_expedia_listing_checkin_guide_body_check_out.additional_properties = d
        return update_expedia_listing_checkin_guide_body_check_out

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
