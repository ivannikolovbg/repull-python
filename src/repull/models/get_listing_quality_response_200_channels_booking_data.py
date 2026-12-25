from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_listing_quality_response_200_channels_booking_data_next_steps_item import GetListingQualityResponse200ChannelsBookingDataNextStepsItem
  from ..models.get_listing_quality_response_200_channels_booking_data_opportunities_type_0_item import GetListingQualityResponse200ChannelsBookingDataOpportunitiesType0Item
  from ..models.get_listing_quality_response_200_channels_booking_data_scores_type_0 import GetListingQualityResponse200ChannelsBookingDataScoresType0
  from ..models.get_listing_quality_response_200_channels_booking_data_subscores_item import GetListingQualityResponse200ChannelsBookingDataSubscoresItem
  from ..models.get_listing_quality_response_200_channels_booking_data_unavailable_item import GetListingQualityResponse200ChannelsBookingDataUnavailableItem





T = TypeVar("T", bound="GetListingQualityResponse200ChannelsBookingData")



@_attrs_define
class GetListingQualityResponse200ChannelsBookingData:
    """ 
        Attributes:
            score (float | None | Unset): Booking.com's page score (content score): how complete the property page is.
                Example: 35.
            out_of (float | None | Unset):  Example: 100.
            area_average_score (float | None | Unset): The average page score of properties in the area. Example: 96.
            next_steps (list[GetListingQualityResponse200ChannelsBookingDataNextStepsItem] | Unset): The page-score steps
                not done yet, then Booking.com's opportunities in its priority order.
            subscores (list[GetListingQualityResponse200ChannelsBookingDataSubscoresItem] | Unset): Each Booking.com score
                as a percentage. A score Booking.com has not given the property is left out.
            scores (GetListingQualityResponse200ChannelsBookingDataScoresType0 | None | Unset): Booking.com's Property
                Scores answer in full: every step, done or not. Null when only the opportunities could be read.
            opportunities (list[GetListingQualityResponse200ChannelsBookingDataOpportunitiesType0Item] | None | Unset):
                Booking.com's opportunities in full, in its order. Null when only the scores could be read.
            unavailable (list[GetListingQualityResponse200ChannelsBookingDataUnavailableItem] | Unset): Present only when
                one of the two reads failed while the other answered: the failed part with Booking.com's reason.
     """

    score: float | None | Unset = UNSET
    out_of: float | None | Unset = UNSET
    area_average_score: float | None | Unset = UNSET
    next_steps: list[GetListingQualityResponse200ChannelsBookingDataNextStepsItem] | Unset = UNSET
    subscores: list[GetListingQualityResponse200ChannelsBookingDataSubscoresItem] | Unset = UNSET
    scores: GetListingQualityResponse200ChannelsBookingDataScoresType0 | None | Unset = UNSET
    opportunities: list[GetListingQualityResponse200ChannelsBookingDataOpportunitiesType0Item] | None | Unset = UNSET
    unavailable: list[GetListingQualityResponse200ChannelsBookingDataUnavailableItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_listing_quality_response_200_channels_booking_data_next_steps_item import GetListingQualityResponse200ChannelsBookingDataNextStepsItem
        from ..models.get_listing_quality_response_200_channels_booking_data_opportunities_type_0_item import GetListingQualityResponse200ChannelsBookingDataOpportunitiesType0Item
        from ..models.get_listing_quality_response_200_channels_booking_data_scores_type_0 import GetListingQualityResponse200ChannelsBookingDataScoresType0
        from ..models.get_listing_quality_response_200_channels_booking_data_subscores_item import GetListingQualityResponse200ChannelsBookingDataSubscoresItem
        from ..models.get_listing_quality_response_200_channels_booking_data_unavailable_item import GetListingQualityResponse200ChannelsBookingDataUnavailableItem
        score: float | None | Unset
        if isinstance(self.score, Unset):
            score = UNSET
        else:
            score = self.score

        out_of: float | None | Unset
        if isinstance(self.out_of, Unset):
            out_of = UNSET
        else:
            out_of = self.out_of

        area_average_score: float | None | Unset
        if isinstance(self.area_average_score, Unset):
            area_average_score = UNSET
        else:
            area_average_score = self.area_average_score

        next_steps: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.next_steps, Unset):
            next_steps = []
            for next_steps_item_data in self.next_steps:
                next_steps_item = next_steps_item_data.to_dict()
                next_steps.append(next_steps_item)



        subscores: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.subscores, Unset):
            subscores = []
            for subscores_item_data in self.subscores:
                subscores_item = subscores_item_data.to_dict()
                subscores.append(subscores_item)



        scores: dict[str, Any] | None | Unset
        if isinstance(self.scores, Unset):
            scores = UNSET
        elif isinstance(self.scores, GetListingQualityResponse200ChannelsBookingDataScoresType0):
            scores = self.scores.to_dict()
        else:
            scores = self.scores

        opportunities: list[dict[str, Any]] | None | Unset
        if isinstance(self.opportunities, Unset):
            opportunities = UNSET
        elif isinstance(self.opportunities, list):
            opportunities = []
            for opportunities_type_0_item_data in self.opportunities:
                opportunities_type_0_item = opportunities_type_0_item_data.to_dict()
                opportunities.append(opportunities_type_0_item)


        else:
            opportunities = self.opportunities

        unavailable: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.unavailable, Unset):
            unavailable = []
            for unavailable_item_data in self.unavailable:
                unavailable_item = unavailable_item_data.to_dict()
                unavailable.append(unavailable_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if score is not UNSET:
            field_dict["score"] = score
        if out_of is not UNSET:
            field_dict["outOf"] = out_of
        if area_average_score is not UNSET:
            field_dict["areaAverageScore"] = area_average_score
        if next_steps is not UNSET:
            field_dict["nextSteps"] = next_steps
        if subscores is not UNSET:
            field_dict["subscores"] = subscores
        if scores is not UNSET:
            field_dict["scores"] = scores
        if opportunities is not UNSET:
            field_dict["opportunities"] = opportunities
        if unavailable is not UNSET:
            field_dict["unavailable"] = unavailable

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_listing_quality_response_200_channels_booking_data_next_steps_item import GetListingQualityResponse200ChannelsBookingDataNextStepsItem
        from ..models.get_listing_quality_response_200_channels_booking_data_opportunities_type_0_item import GetListingQualityResponse200ChannelsBookingDataOpportunitiesType0Item
        from ..models.get_listing_quality_response_200_channels_booking_data_scores_type_0 import GetListingQualityResponse200ChannelsBookingDataScoresType0
        from ..models.get_listing_quality_response_200_channels_booking_data_subscores_item import GetListingQualityResponse200ChannelsBookingDataSubscoresItem
        from ..models.get_listing_quality_response_200_channels_booking_data_unavailable_item import GetListingQualityResponse200ChannelsBookingDataUnavailableItem
        d = dict(src_dict)
        def _parse_score(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        score = _parse_score(d.pop("score", UNSET))


        def _parse_out_of(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        out_of = _parse_out_of(d.pop("outOf", UNSET))


        def _parse_area_average_score(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        area_average_score = _parse_area_average_score(d.pop("areaAverageScore", UNSET))


        _next_steps = d.pop("nextSteps", UNSET)
        next_steps: list[GetListingQualityResponse200ChannelsBookingDataNextStepsItem] | Unset = UNSET
        if _next_steps is not UNSET:
            next_steps = []
            for next_steps_item_data in _next_steps:
                next_steps_item = GetListingQualityResponse200ChannelsBookingDataNextStepsItem.from_dict(next_steps_item_data)



                next_steps.append(next_steps_item)


        _subscores = d.pop("subscores", UNSET)
        subscores: list[GetListingQualityResponse200ChannelsBookingDataSubscoresItem] | Unset = UNSET
        if _subscores is not UNSET:
            subscores = []
            for subscores_item_data in _subscores:
                subscores_item = GetListingQualityResponse200ChannelsBookingDataSubscoresItem.from_dict(subscores_item_data)



                subscores.append(subscores_item)


        def _parse_scores(data: object) -> GetListingQualityResponse200ChannelsBookingDataScoresType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                scores_type_0 = GetListingQualityResponse200ChannelsBookingDataScoresType0.from_dict(data)



                return scores_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetListingQualityResponse200ChannelsBookingDataScoresType0 | None | Unset, data)

        scores = _parse_scores(d.pop("scores", UNSET))


        def _parse_opportunities(data: object) -> list[GetListingQualityResponse200ChannelsBookingDataOpportunitiesType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                opportunities_type_0 = []
                _opportunities_type_0 = data
                for opportunities_type_0_item_data in (_opportunities_type_0):
                    opportunities_type_0_item = GetListingQualityResponse200ChannelsBookingDataOpportunitiesType0Item.from_dict(opportunities_type_0_item_data)



                    opportunities_type_0.append(opportunities_type_0_item)

                return opportunities_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[GetListingQualityResponse200ChannelsBookingDataOpportunitiesType0Item] | None | Unset, data)

        opportunities = _parse_opportunities(d.pop("opportunities", UNSET))


        _unavailable = d.pop("unavailable", UNSET)
        unavailable: list[GetListingQualityResponse200ChannelsBookingDataUnavailableItem] | Unset = UNSET
        if _unavailable is not UNSET:
            unavailable = []
            for unavailable_item_data in _unavailable:
                unavailable_item = GetListingQualityResponse200ChannelsBookingDataUnavailableItem.from_dict(unavailable_item_data)



                unavailable.append(unavailable_item)


        get_listing_quality_response_200_channels_booking_data = cls(
            score=score,
            out_of=out_of,
            area_average_score=area_average_score,
            next_steps=next_steps,
            subscores=subscores,
            scores=scores,
            opportunities=opportunities,
            unavailable=unavailable,
        )


        get_listing_quality_response_200_channels_booking_data.additional_properties = d
        return get_listing_quality_response_200_channels_booking_data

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
