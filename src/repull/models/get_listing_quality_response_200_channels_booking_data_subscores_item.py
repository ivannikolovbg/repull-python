from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_listing_quality_response_200_channels_booking_data_subscores_item_page import GetListingQualityResponse200ChannelsBookingDataSubscoresItemPage
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="GetListingQualityResponse200ChannelsBookingDataSubscoresItem")



@_attrs_define
class GetListingQualityResponse200ChannelsBookingDataSubscoresItem:
    """ 
        Attributes:
            page (GetListingQualityResponse200ChannelsBookingDataSubscoresItemPage | Unset):
            percent (float | None | Unset):
            gain (float | None | Unset): Always null on Booking.com.
            score (float | None | Unset):
            out_of (float | None | Unset):
     """

    page: GetListingQualityResponse200ChannelsBookingDataSubscoresItemPage | Unset = UNSET
    percent: float | None | Unset = UNSET
    gain: float | None | Unset = UNSET
    score: float | None | Unset = UNSET
    out_of: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        page: str | Unset = UNSET
        if not isinstance(self.page, Unset):
            page = self.page.value


        percent: float | None | Unset
        if isinstance(self.percent, Unset):
            percent = UNSET
        else:
            percent = self.percent

        gain: float | None | Unset
        if isinstance(self.gain, Unset):
            gain = UNSET
        else:
            gain = self.gain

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


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if page is not UNSET:
            field_dict["page"] = page
        if percent is not UNSET:
            field_dict["percent"] = percent
        if gain is not UNSET:
            field_dict["gain"] = gain
        if score is not UNSET:
            field_dict["score"] = score
        if out_of is not UNSET:
            field_dict["outOf"] = out_of

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _page = d.pop("page", UNSET)
        page: GetListingQualityResponse200ChannelsBookingDataSubscoresItemPage | Unset
        if isinstance(_page,  Unset):
            page = UNSET
        else:
            page = GetListingQualityResponse200ChannelsBookingDataSubscoresItemPage(_page)




        def _parse_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        percent = _parse_percent(d.pop("percent", UNSET))


        def _parse_gain(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        gain = _parse_gain(d.pop("gain", UNSET))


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


        get_listing_quality_response_200_channels_booking_data_subscores_item = cls(
            page=page,
            percent=percent,
            gain=gain,
            score=score,
            out_of=out_of,
        )


        get_listing_quality_response_200_channels_booking_data_subscores_item.additional_properties = d
        return get_listing_quality_response_200_channels_booking_data_subscores_item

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
