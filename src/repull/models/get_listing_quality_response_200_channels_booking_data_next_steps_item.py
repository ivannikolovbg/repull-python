from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_listing_quality_response_200_channels_booking_data_next_steps_item_source import GetListingQualityResponse200ChannelsBookingDataNextStepsItemSource
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="GetListingQualityResponse200ChannelsBookingDataNextStepsItem")



@_attrs_define
class GetListingQualityResponse200ChannelsBookingDataNextStepsItem:
    """ 
        Attributes:
            id (str | Unset): Booking.com's id for the step (`metricId`) or the opportunity (`opportunityId`).
            source (GetListingQualityResponse200ChannelsBookingDataNextStepsItemSource | Unset):
            title (None | str | Unset):
            description (None | str | Unset):
            points (float | None | Unset): Always null: Booking.com does not say how many points a step is worth.
            attention (None | str | Unset): Always null on Booking.com.
            link (None | str | Unset): Booking.com's page for the opportunity, when it has one.
     """

    id: str | Unset = UNSET
    source: GetListingQualityResponse200ChannelsBookingDataNextStepsItemSource | Unset = UNSET
    title: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    points: float | None | Unset = UNSET
    attention: None | str | Unset = UNSET
    link: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source.value


        title: None | str | Unset
        if isinstance(self.title, Unset):
            title = UNSET
        else:
            title = self.title

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        points: float | None | Unset
        if isinstance(self.points, Unset):
            points = UNSET
        else:
            points = self.points

        attention: None | str | Unset
        if isinstance(self.attention, Unset):
            attention = UNSET
        else:
            attention = self.attention

        link: None | str | Unset
        if isinstance(self.link, Unset):
            link = UNSET
        else:
            link = self.link


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if source is not UNSET:
            field_dict["source"] = source
        if title is not UNSET:
            field_dict["title"] = title
        if description is not UNSET:
            field_dict["description"] = description
        if points is not UNSET:
            field_dict["points"] = points
        if attention is not UNSET:
            field_dict["attention"] = attention
        if link is not UNSET:
            field_dict["link"] = link

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        _source = d.pop("source", UNSET)
        source: GetListingQualityResponse200ChannelsBookingDataNextStepsItemSource | Unset
        if isinstance(_source,  Unset):
            source = UNSET
        else:
            source = GetListingQualityResponse200ChannelsBookingDataNextStepsItemSource(_source)




        def _parse_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        title = _parse_title(d.pop("title", UNSET))


        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        def _parse_points(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        points = _parse_points(d.pop("points", UNSET))


        def _parse_attention(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        attention = _parse_attention(d.pop("attention", UNSET))


        def _parse_link(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        link = _parse_link(d.pop("link", UNSET))


        get_listing_quality_response_200_channels_booking_data_next_steps_item = cls(
            id=id,
            source=source,
            title=title,
            description=description,
            points=points,
            attention=attention,
            link=link,
        )


        get_listing_quality_response_200_channels_booking_data_next_steps_item.additional_properties = d
        return get_listing_quality_response_200_channels_booking_data_next_steps_item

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
