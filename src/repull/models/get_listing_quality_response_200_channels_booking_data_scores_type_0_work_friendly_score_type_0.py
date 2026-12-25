from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_listing_quality_response_200_channels_booking_data_scores_type_0_work_friendly_score_type_0_property_improvements_item import GetListingQualityResponse200ChannelsBookingDataScoresType0WorkFriendlyScoreType0PropertyImprovementsItem
  from ..models.get_listing_quality_response_200_channels_booking_data_scores_type_0_work_friendly_score_type_0_units_item import GetListingQualityResponse200ChannelsBookingDataScoresType0WorkFriendlyScoreType0UnitsItem





T = TypeVar("T", bound="GetListingQualityResponse200ChannelsBookingDataScoresType0WorkFriendlyScoreType0")



@_attrs_define
class GetListingQualityResponse200ChannelsBookingDataScoresType0WorkFriendlyScoreType0:
    """ 
        Attributes:
            score (float | None | Unset):
            max_score (float | None | Unset):
            property_improvements
                (list[GetListingQualityResponse200ChannelsBookingDataScoresType0WorkFriendlyScoreType0PropertyImprovementsItem]
                | Unset):
            units (list[GetListingQualityResponse200ChannelsBookingDataScoresType0WorkFriendlyScoreType0UnitsItem] | Unset):
     """

    score: float | None | Unset = UNSET
    max_score: float | None | Unset = UNSET
    property_improvements: list[GetListingQualityResponse200ChannelsBookingDataScoresType0WorkFriendlyScoreType0PropertyImprovementsItem] | Unset = UNSET
    units: list[GetListingQualityResponse200ChannelsBookingDataScoresType0WorkFriendlyScoreType0UnitsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_listing_quality_response_200_channels_booking_data_scores_type_0_work_friendly_score_type_0_property_improvements_item import GetListingQualityResponse200ChannelsBookingDataScoresType0WorkFriendlyScoreType0PropertyImprovementsItem
        from ..models.get_listing_quality_response_200_channels_booking_data_scores_type_0_work_friendly_score_type_0_units_item import GetListingQualityResponse200ChannelsBookingDataScoresType0WorkFriendlyScoreType0UnitsItem
        score: float | None | Unset
        if isinstance(self.score, Unset):
            score = UNSET
        else:
            score = self.score

        max_score: float | None | Unset
        if isinstance(self.max_score, Unset):
            max_score = UNSET
        else:
            max_score = self.max_score

        property_improvements: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.property_improvements, Unset):
            property_improvements = []
            for property_improvements_item_data in self.property_improvements:
                property_improvements_item = property_improvements_item_data.to_dict()
                property_improvements.append(property_improvements_item)



        units: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.units, Unset):
            units = []
            for units_item_data in self.units:
                units_item = units_item_data.to_dict()
                units.append(units_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if score is not UNSET:
            field_dict["score"] = score
        if max_score is not UNSET:
            field_dict["maxScore"] = max_score
        if property_improvements is not UNSET:
            field_dict["propertyImprovements"] = property_improvements
        if units is not UNSET:
            field_dict["units"] = units

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_listing_quality_response_200_channels_booking_data_scores_type_0_work_friendly_score_type_0_property_improvements_item import GetListingQualityResponse200ChannelsBookingDataScoresType0WorkFriendlyScoreType0PropertyImprovementsItem
        from ..models.get_listing_quality_response_200_channels_booking_data_scores_type_0_work_friendly_score_type_0_units_item import GetListingQualityResponse200ChannelsBookingDataScoresType0WorkFriendlyScoreType0UnitsItem
        d = dict(src_dict)
        def _parse_score(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        score = _parse_score(d.pop("score", UNSET))


        def _parse_max_score(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        max_score = _parse_max_score(d.pop("maxScore", UNSET))


        _property_improvements = d.pop("propertyImprovements", UNSET)
        property_improvements: list[GetListingQualityResponse200ChannelsBookingDataScoresType0WorkFriendlyScoreType0PropertyImprovementsItem] | Unset = UNSET
        if _property_improvements is not UNSET:
            property_improvements = []
            for property_improvements_item_data in _property_improvements:
                property_improvements_item = GetListingQualityResponse200ChannelsBookingDataScoresType0WorkFriendlyScoreType0PropertyImprovementsItem.from_dict(property_improvements_item_data)



                property_improvements.append(property_improvements_item)


        _units = d.pop("units", UNSET)
        units: list[GetListingQualityResponse200ChannelsBookingDataScoresType0WorkFriendlyScoreType0UnitsItem] | Unset = UNSET
        if _units is not UNSET:
            units = []
            for units_item_data in _units:
                units_item = GetListingQualityResponse200ChannelsBookingDataScoresType0WorkFriendlyScoreType0UnitsItem.from_dict(units_item_data)



                units.append(units_item)


        get_listing_quality_response_200_channels_booking_data_scores_type_0_work_friendly_score_type_0 = cls(
            score=score,
            max_score=max_score,
            property_improvements=property_improvements,
            units=units,
        )


        get_listing_quality_response_200_channels_booking_data_scores_type_0_work_friendly_score_type_0.additional_properties = d
        return get_listing_quality_response_200_channels_booking_data_scores_type_0_work_friendly_score_type_0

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
