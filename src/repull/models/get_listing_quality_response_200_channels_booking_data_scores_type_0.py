from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_listing_quality_response_200_channels_booking_data_scores_type_0_content_score_type_0 import GetListingQualityResponse200ChannelsBookingDataScoresType0ContentScoreType0
  from ..models.get_listing_quality_response_200_channels_booking_data_scores_type_0_quality_rating_type_0 import GetListingQualityResponse200ChannelsBookingDataScoresType0QualityRatingType0
  from ..models.get_listing_quality_response_200_channels_booking_data_scores_type_0_review_score_type_0 import GetListingQualityResponse200ChannelsBookingDataScoresType0ReviewScoreType0
  from ..models.get_listing_quality_response_200_channels_booking_data_scores_type_0_work_friendly_score_type_0 import GetListingQualityResponse200ChannelsBookingDataScoresType0WorkFriendlyScoreType0





T = TypeVar("T", bound="GetListingQualityResponse200ChannelsBookingDataScoresType0")



@_attrs_define
class GetListingQualityResponse200ChannelsBookingDataScoresType0:
    """ Booking.com's Property Scores answer in full: every step, done or not. Null when only the opportunities could be
    read.

        Attributes:
            content_score (GetListingQualityResponse200ChannelsBookingDataScoresType0ContentScoreType0 | None | Unset):
            quality_rating (GetListingQualityResponse200ChannelsBookingDataScoresType0QualityRatingType0 | None | Unset):
            review_score (GetListingQualityResponse200ChannelsBookingDataScoresType0ReviewScoreType0 | None | Unset):
            work_friendly_score (GetListingQualityResponse200ChannelsBookingDataScoresType0WorkFriendlyScoreType0 | None |
                Unset):
     """

    content_score: GetListingQualityResponse200ChannelsBookingDataScoresType0ContentScoreType0 | None | Unset = UNSET
    quality_rating: GetListingQualityResponse200ChannelsBookingDataScoresType0QualityRatingType0 | None | Unset = UNSET
    review_score: GetListingQualityResponse200ChannelsBookingDataScoresType0ReviewScoreType0 | None | Unset = UNSET
    work_friendly_score: GetListingQualityResponse200ChannelsBookingDataScoresType0WorkFriendlyScoreType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_listing_quality_response_200_channels_booking_data_scores_type_0_content_score_type_0 import GetListingQualityResponse200ChannelsBookingDataScoresType0ContentScoreType0
        from ..models.get_listing_quality_response_200_channels_booking_data_scores_type_0_quality_rating_type_0 import GetListingQualityResponse200ChannelsBookingDataScoresType0QualityRatingType0
        from ..models.get_listing_quality_response_200_channels_booking_data_scores_type_0_review_score_type_0 import GetListingQualityResponse200ChannelsBookingDataScoresType0ReviewScoreType0
        from ..models.get_listing_quality_response_200_channels_booking_data_scores_type_0_work_friendly_score_type_0 import GetListingQualityResponse200ChannelsBookingDataScoresType0WorkFriendlyScoreType0
        content_score: dict[str, Any] | None | Unset
        if isinstance(self.content_score, Unset):
            content_score = UNSET
        elif isinstance(self.content_score, GetListingQualityResponse200ChannelsBookingDataScoresType0ContentScoreType0):
            content_score = self.content_score.to_dict()
        else:
            content_score = self.content_score

        quality_rating: dict[str, Any] | None | Unset
        if isinstance(self.quality_rating, Unset):
            quality_rating = UNSET
        elif isinstance(self.quality_rating, GetListingQualityResponse200ChannelsBookingDataScoresType0QualityRatingType0):
            quality_rating = self.quality_rating.to_dict()
        else:
            quality_rating = self.quality_rating

        review_score: dict[str, Any] | None | Unset
        if isinstance(self.review_score, Unset):
            review_score = UNSET
        elif isinstance(self.review_score, GetListingQualityResponse200ChannelsBookingDataScoresType0ReviewScoreType0):
            review_score = self.review_score.to_dict()
        else:
            review_score = self.review_score

        work_friendly_score: dict[str, Any] | None | Unset
        if isinstance(self.work_friendly_score, Unset):
            work_friendly_score = UNSET
        elif isinstance(self.work_friendly_score, GetListingQualityResponse200ChannelsBookingDataScoresType0WorkFriendlyScoreType0):
            work_friendly_score = self.work_friendly_score.to_dict()
        else:
            work_friendly_score = self.work_friendly_score


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if content_score is not UNSET:
            field_dict["contentScore"] = content_score
        if quality_rating is not UNSET:
            field_dict["qualityRating"] = quality_rating
        if review_score is not UNSET:
            field_dict["reviewScore"] = review_score
        if work_friendly_score is not UNSET:
            field_dict["workFriendlyScore"] = work_friendly_score

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_listing_quality_response_200_channels_booking_data_scores_type_0_content_score_type_0 import GetListingQualityResponse200ChannelsBookingDataScoresType0ContentScoreType0
        from ..models.get_listing_quality_response_200_channels_booking_data_scores_type_0_quality_rating_type_0 import GetListingQualityResponse200ChannelsBookingDataScoresType0QualityRatingType0
        from ..models.get_listing_quality_response_200_channels_booking_data_scores_type_0_review_score_type_0 import GetListingQualityResponse200ChannelsBookingDataScoresType0ReviewScoreType0
        from ..models.get_listing_quality_response_200_channels_booking_data_scores_type_0_work_friendly_score_type_0 import GetListingQualityResponse200ChannelsBookingDataScoresType0WorkFriendlyScoreType0
        d = dict(src_dict)
        def _parse_content_score(data: object) -> GetListingQualityResponse200ChannelsBookingDataScoresType0ContentScoreType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                content_score_type_0 = GetListingQualityResponse200ChannelsBookingDataScoresType0ContentScoreType0.from_dict(data)



                return content_score_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetListingQualityResponse200ChannelsBookingDataScoresType0ContentScoreType0 | None | Unset, data)

        content_score = _parse_content_score(d.pop("contentScore", UNSET))


        def _parse_quality_rating(data: object) -> GetListingQualityResponse200ChannelsBookingDataScoresType0QualityRatingType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                quality_rating_type_0 = GetListingQualityResponse200ChannelsBookingDataScoresType0QualityRatingType0.from_dict(data)



                return quality_rating_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetListingQualityResponse200ChannelsBookingDataScoresType0QualityRatingType0 | None | Unset, data)

        quality_rating = _parse_quality_rating(d.pop("qualityRating", UNSET))


        def _parse_review_score(data: object) -> GetListingQualityResponse200ChannelsBookingDataScoresType0ReviewScoreType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                review_score_type_0 = GetListingQualityResponse200ChannelsBookingDataScoresType0ReviewScoreType0.from_dict(data)



                return review_score_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetListingQualityResponse200ChannelsBookingDataScoresType0ReviewScoreType0 | None | Unset, data)

        review_score = _parse_review_score(d.pop("reviewScore", UNSET))


        def _parse_work_friendly_score(data: object) -> GetListingQualityResponse200ChannelsBookingDataScoresType0WorkFriendlyScoreType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                work_friendly_score_type_0 = GetListingQualityResponse200ChannelsBookingDataScoresType0WorkFriendlyScoreType0.from_dict(data)



                return work_friendly_score_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetListingQualityResponse200ChannelsBookingDataScoresType0WorkFriendlyScoreType0 | None | Unset, data)

        work_friendly_score = _parse_work_friendly_score(d.pop("workFriendlyScore", UNSET))


        get_listing_quality_response_200_channels_booking_data_scores_type_0 = cls(
            content_score=content_score,
            quality_rating=quality_rating,
            review_score=review_score,
            work_friendly_score=work_friendly_score,
        )


        get_listing_quality_response_200_channels_booking_data_scores_type_0.additional_properties = d
        return get_listing_quality_response_200_channels_booking_data_scores_type_0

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
