from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="GetListingQualityResponse200ChannelsBookingDataScoresType0WorkFriendlyScoreType0UnitsItemImprovementsItem")



@_attrs_define
class GetListingQualityResponse200ChannelsBookingDataScoresType0WorkFriendlyScoreType0UnitsItemImprovementsItem:
    """ 
        Attributes:
            metric_id (str | Unset):
            action (str | Unset):
            done (bool | Unset):
     """

    metric_id: str | Unset = UNSET
    action: str | Unset = UNSET
    done: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        metric_id = self.metric_id

        action = self.action

        done = self.done


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if metric_id is not UNSET:
            field_dict["metricId"] = metric_id
        if action is not UNSET:
            field_dict["action"] = action
        if done is not UNSET:
            field_dict["done"] = done

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        metric_id = d.pop("metricId", UNSET)

        action = d.pop("action", UNSET)

        done = d.pop("done", UNSET)

        get_listing_quality_response_200_channels_booking_data_scores_type_0_work_friendly_score_type_0_units_item_improvements_item = cls(
            metric_id=metric_id,
            action=action,
            done=done,
        )


        get_listing_quality_response_200_channels_booking_data_scores_type_0_work_friendly_score_type_0_units_item_improvements_item.additional_properties = d
        return get_listing_quality_response_200_channels_booking_data_scores_type_0_work_friendly_score_type_0_units_item_improvements_item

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
