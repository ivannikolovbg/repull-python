from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_listing_quality_response_200_channels_booking_data_scores_type_0_work_friendly_score_type_0_units_item_improvements_item import GetListingQualityResponse200ChannelsBookingDataScoresType0WorkFriendlyScoreType0UnitsItemImprovementsItem





T = TypeVar("T", bound="GetListingQualityResponse200ChannelsBookingDataScoresType0WorkFriendlyScoreType0UnitsItem")



@_attrs_define
class GetListingQualityResponse200ChannelsBookingDataScoresType0WorkFriendlyScoreType0UnitsItem:
    """ 
        Attributes:
            unit_id (str | Unset):
            improvements
                (list[GetListingQualityResponse200ChannelsBookingDataScoresType0WorkFriendlyScoreType0UnitsItemImprovementsItem]
                | Unset):
     """

    unit_id: str | Unset = UNSET
    improvements: list[GetListingQualityResponse200ChannelsBookingDataScoresType0WorkFriendlyScoreType0UnitsItemImprovementsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_listing_quality_response_200_channels_booking_data_scores_type_0_work_friendly_score_type_0_units_item_improvements_item import GetListingQualityResponse200ChannelsBookingDataScoresType0WorkFriendlyScoreType0UnitsItemImprovementsItem
        unit_id = self.unit_id

        improvements: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.improvements, Unset):
            improvements = []
            for improvements_item_data in self.improvements:
                improvements_item = improvements_item_data.to_dict()
                improvements.append(improvements_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if unit_id is not UNSET:
            field_dict["unitId"] = unit_id
        if improvements is not UNSET:
            field_dict["improvements"] = improvements

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_listing_quality_response_200_channels_booking_data_scores_type_0_work_friendly_score_type_0_units_item_improvements_item import GetListingQualityResponse200ChannelsBookingDataScoresType0WorkFriendlyScoreType0UnitsItemImprovementsItem
        d = dict(src_dict)
        unit_id = d.pop("unitId", UNSET)

        _improvements = d.pop("improvements", UNSET)
        improvements: list[GetListingQualityResponse200ChannelsBookingDataScoresType0WorkFriendlyScoreType0UnitsItemImprovementsItem] | Unset = UNSET
        if _improvements is not UNSET:
            improvements = []
            for improvements_item_data in _improvements:
                improvements_item = GetListingQualityResponse200ChannelsBookingDataScoresType0WorkFriendlyScoreType0UnitsItemImprovementsItem.from_dict(improvements_item_data)



                improvements.append(improvements_item)


        get_listing_quality_response_200_channels_booking_data_scores_type_0_work_friendly_score_type_0_units_item = cls(
            unit_id=unit_id,
            improvements=improvements,
        )


        get_listing_quality_response_200_channels_booking_data_scores_type_0_work_friendly_score_type_0_units_item.additional_properties = d
        return get_listing_quality_response_200_channels_booking_data_scores_type_0_work_friendly_score_type_0_units_item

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
