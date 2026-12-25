from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_listing_quality_response_200_channels_booking_data_scores_type_0_quality_rating_type_0_eligibility_criteria_item import GetListingQualityResponse200ChannelsBookingDataScoresType0QualityRatingType0EligibilityCriteriaItem
  from ..models.get_listing_quality_response_200_channels_booking_data_scores_type_0_quality_rating_type_0_improvements_item import GetListingQualityResponse200ChannelsBookingDataScoresType0QualityRatingType0ImprovementsItem





T = TypeVar("T", bound="GetListingQualityResponse200ChannelsBookingDataScoresType0QualityRatingType0")



@_attrs_define
class GetListingQualityResponse200ChannelsBookingDataScoresType0QualityRatingType0:
    """ 
        Attributes:
            score (float | None | Unset):
            max_score (float | None | Unset):
            eligible (bool | Unset):
            improvements (list[GetListingQualityResponse200ChannelsBookingDataScoresType0QualityRatingType0ImprovementsItem]
                | Unset):
            eligibility_criteria
                (list[GetListingQualityResponse200ChannelsBookingDataScoresType0QualityRatingType0EligibilityCriteriaItem] |
                Unset):
     """

    score: float | None | Unset = UNSET
    max_score: float | None | Unset = UNSET
    eligible: bool | Unset = UNSET
    improvements: list[GetListingQualityResponse200ChannelsBookingDataScoresType0QualityRatingType0ImprovementsItem] | Unset = UNSET
    eligibility_criteria: list[GetListingQualityResponse200ChannelsBookingDataScoresType0QualityRatingType0EligibilityCriteriaItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_listing_quality_response_200_channels_booking_data_scores_type_0_quality_rating_type_0_eligibility_criteria_item import GetListingQualityResponse200ChannelsBookingDataScoresType0QualityRatingType0EligibilityCriteriaItem
        from ..models.get_listing_quality_response_200_channels_booking_data_scores_type_0_quality_rating_type_0_improvements_item import GetListingQualityResponse200ChannelsBookingDataScoresType0QualityRatingType0ImprovementsItem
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

        eligible = self.eligible

        improvements: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.improvements, Unset):
            improvements = []
            for improvements_item_data in self.improvements:
                improvements_item = improvements_item_data.to_dict()
                improvements.append(improvements_item)



        eligibility_criteria: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.eligibility_criteria, Unset):
            eligibility_criteria = []
            for eligibility_criteria_item_data in self.eligibility_criteria:
                eligibility_criteria_item = eligibility_criteria_item_data.to_dict()
                eligibility_criteria.append(eligibility_criteria_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if score is not UNSET:
            field_dict["score"] = score
        if max_score is not UNSET:
            field_dict["maxScore"] = max_score
        if eligible is not UNSET:
            field_dict["eligible"] = eligible
        if improvements is not UNSET:
            field_dict["improvements"] = improvements
        if eligibility_criteria is not UNSET:
            field_dict["eligibilityCriteria"] = eligibility_criteria

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_listing_quality_response_200_channels_booking_data_scores_type_0_quality_rating_type_0_eligibility_criteria_item import GetListingQualityResponse200ChannelsBookingDataScoresType0QualityRatingType0EligibilityCriteriaItem
        from ..models.get_listing_quality_response_200_channels_booking_data_scores_type_0_quality_rating_type_0_improvements_item import GetListingQualityResponse200ChannelsBookingDataScoresType0QualityRatingType0ImprovementsItem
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


        eligible = d.pop("eligible", UNSET)

        _improvements = d.pop("improvements", UNSET)
        improvements: list[GetListingQualityResponse200ChannelsBookingDataScoresType0QualityRatingType0ImprovementsItem] | Unset = UNSET
        if _improvements is not UNSET:
            improvements = []
            for improvements_item_data in _improvements:
                improvements_item = GetListingQualityResponse200ChannelsBookingDataScoresType0QualityRatingType0ImprovementsItem.from_dict(improvements_item_data)



                improvements.append(improvements_item)


        _eligibility_criteria = d.pop("eligibilityCriteria", UNSET)
        eligibility_criteria: list[GetListingQualityResponse200ChannelsBookingDataScoresType0QualityRatingType0EligibilityCriteriaItem] | Unset = UNSET
        if _eligibility_criteria is not UNSET:
            eligibility_criteria = []
            for eligibility_criteria_item_data in _eligibility_criteria:
                eligibility_criteria_item = GetListingQualityResponse200ChannelsBookingDataScoresType0QualityRatingType0EligibilityCriteriaItem.from_dict(eligibility_criteria_item_data)



                eligibility_criteria.append(eligibility_criteria_item)


        get_listing_quality_response_200_channels_booking_data_scores_type_0_quality_rating_type_0 = cls(
            score=score,
            max_score=max_score,
            eligible=eligible,
            improvements=improvements,
            eligibility_criteria=eligibility_criteria,
        )


        get_listing_quality_response_200_channels_booking_data_scores_type_0_quality_rating_type_0.additional_properties = d
        return get_listing_quality_response_200_channels_booking_data_scores_type_0_quality_rating_type_0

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
