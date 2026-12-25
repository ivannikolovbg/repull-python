from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_listing_quality_response_200_channels_expedia_data_next_steps_item import GetListingQualityResponse200ChannelsExpediaDataNextStepsItem
  from ..models.get_listing_quality_response_200_channels_expedia_data_subscores_item import GetListingQualityResponse200ChannelsExpediaDataSubscoresItem





T = TypeVar("T", bound="GetListingQualityResponse200ChannelsExpediaData")



@_attrs_define
class GetListingQualityResponse200ChannelsExpediaData:
    """ 
        Attributes:
            score (float | None | Unset):
            out_of (float | None | Unset):
            next_steps (list[GetListingQualityResponse200ChannelsExpediaDataNextStepsItem] | Unset):
            subscores (list[GetListingQualityResponse200ChannelsExpediaDataSubscoresItem] | Unset):
     """

    score: float | None | Unset = UNSET
    out_of: float | None | Unset = UNSET
    next_steps: list[GetListingQualityResponse200ChannelsExpediaDataNextStepsItem] | Unset = UNSET
    subscores: list[GetListingQualityResponse200ChannelsExpediaDataSubscoresItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_listing_quality_response_200_channels_expedia_data_next_steps_item import GetListingQualityResponse200ChannelsExpediaDataNextStepsItem
        from ..models.get_listing_quality_response_200_channels_expedia_data_subscores_item import GetListingQualityResponse200ChannelsExpediaDataSubscoresItem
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




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if score is not UNSET:
            field_dict["score"] = score
        if out_of is not UNSET:
            field_dict["outOf"] = out_of
        if next_steps is not UNSET:
            field_dict["nextSteps"] = next_steps
        if subscores is not UNSET:
            field_dict["subscores"] = subscores

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_listing_quality_response_200_channels_expedia_data_next_steps_item import GetListingQualityResponse200ChannelsExpediaDataNextStepsItem
        from ..models.get_listing_quality_response_200_channels_expedia_data_subscores_item import GetListingQualityResponse200ChannelsExpediaDataSubscoresItem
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


        _next_steps = d.pop("nextSteps", UNSET)
        next_steps: list[GetListingQualityResponse200ChannelsExpediaDataNextStepsItem] | Unset = UNSET
        if _next_steps is not UNSET:
            next_steps = []
            for next_steps_item_data in _next_steps:
                next_steps_item = GetListingQualityResponse200ChannelsExpediaDataNextStepsItem.from_dict(next_steps_item_data)



                next_steps.append(next_steps_item)


        _subscores = d.pop("subscores", UNSET)
        subscores: list[GetListingQualityResponse200ChannelsExpediaDataSubscoresItem] | Unset = UNSET
        if _subscores is not UNSET:
            subscores = []
            for subscores_item_data in _subscores:
                subscores_item = GetListingQualityResponse200ChannelsExpediaDataSubscoresItem.from_dict(subscores_item_data)



                subscores.append(subscores_item)


        get_listing_quality_response_200_channels_expedia_data = cls(
            score=score,
            out_of=out_of,
            next_steps=next_steps,
            subscores=subscores,
        )


        get_listing_quality_response_200_channels_expedia_data.additional_properties = d
        return get_listing_quality_response_200_channels_expedia_data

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
