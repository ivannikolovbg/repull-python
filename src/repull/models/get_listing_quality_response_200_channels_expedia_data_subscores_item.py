from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="GetListingQualityResponse200ChannelsExpediaDataSubscoresItem")



@_attrs_define
class GetListingQualityResponse200ChannelsExpediaDataSubscoresItem:
    """ 
        Attributes:
            page (str | Unset):
            percent (float | None | Unset):
            gain (float | None | Unset):
     """

    page: str | Unset = UNSET
    percent: float | None | Unset = UNSET
    gain: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        page = self.page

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

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        page = d.pop("page", UNSET)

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


        get_listing_quality_response_200_channels_expedia_data_subscores_item = cls(
            page=page,
            percent=percent,
            gain=gain,
        )


        get_listing_quality_response_200_channels_expedia_data_subscores_item.additional_properties = d
        return get_listing_quality_response_200_channels_expedia_data_subscores_item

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
