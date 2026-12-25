from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_listing_quality_response_200_channels_booking_data_opportunities_type_0_item_implementation_data_item import GetListingQualityResponse200ChannelsBookingDataOpportunitiesType0ItemImplementationDataItem





T = TypeVar("T", bound="GetListingQualityResponse200ChannelsBookingDataOpportunitiesType0Item")



@_attrs_define
class GetListingQualityResponse200ChannelsBookingDataOpportunitiesType0Item:
    """ 
        Attributes:
            opportunity_id (str | Unset):
            title (None | str | Unset):
            description (None | str | Unset):
            instructions (None | str | Unset):
            cta (None | str | Unset):
            implementation (None | str | Unset): `TOGGLE`, `REDIRECT` or `PROVIDER`.
            url (None | str | Unset):
            destination_api (None | str | Unset):
            categories (list[str] | Unset):
            implementation_data
                (list[GetListingQualityResponse200ChannelsBookingDataOpportunitiesType0ItemImplementationDataItem] | Unset):
     """

    opportunity_id: str | Unset = UNSET
    title: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    instructions: None | str | Unset = UNSET
    cta: None | str | Unset = UNSET
    implementation: None | str | Unset = UNSET
    url: None | str | Unset = UNSET
    destination_api: None | str | Unset = UNSET
    categories: list[str] | Unset = UNSET
    implementation_data: list[GetListingQualityResponse200ChannelsBookingDataOpportunitiesType0ItemImplementationDataItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_listing_quality_response_200_channels_booking_data_opportunities_type_0_item_implementation_data_item import GetListingQualityResponse200ChannelsBookingDataOpportunitiesType0ItemImplementationDataItem
        opportunity_id = self.opportunity_id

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

        instructions: None | str | Unset
        if isinstance(self.instructions, Unset):
            instructions = UNSET
        else:
            instructions = self.instructions

        cta: None | str | Unset
        if isinstance(self.cta, Unset):
            cta = UNSET
        else:
            cta = self.cta

        implementation: None | str | Unset
        if isinstance(self.implementation, Unset):
            implementation = UNSET
        else:
            implementation = self.implementation

        url: None | str | Unset
        if isinstance(self.url, Unset):
            url = UNSET
        else:
            url = self.url

        destination_api: None | str | Unset
        if isinstance(self.destination_api, Unset):
            destination_api = UNSET
        else:
            destination_api = self.destination_api

        categories: list[str] | Unset = UNSET
        if not isinstance(self.categories, Unset):
            categories = self.categories



        implementation_data: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.implementation_data, Unset):
            implementation_data = []
            for implementation_data_item_data in self.implementation_data:
                implementation_data_item = implementation_data_item_data.to_dict()
                implementation_data.append(implementation_data_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if opportunity_id is not UNSET:
            field_dict["opportunityId"] = opportunity_id
        if title is not UNSET:
            field_dict["title"] = title
        if description is not UNSET:
            field_dict["description"] = description
        if instructions is not UNSET:
            field_dict["instructions"] = instructions
        if cta is not UNSET:
            field_dict["cta"] = cta
        if implementation is not UNSET:
            field_dict["implementation"] = implementation
        if url is not UNSET:
            field_dict["url"] = url
        if destination_api is not UNSET:
            field_dict["destinationApi"] = destination_api
        if categories is not UNSET:
            field_dict["categories"] = categories
        if implementation_data is not UNSET:
            field_dict["implementationData"] = implementation_data

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_listing_quality_response_200_channels_booking_data_opportunities_type_0_item_implementation_data_item import GetListingQualityResponse200ChannelsBookingDataOpportunitiesType0ItemImplementationDataItem
        d = dict(src_dict)
        opportunity_id = d.pop("opportunityId", UNSET)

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


        def _parse_instructions(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        instructions = _parse_instructions(d.pop("instructions", UNSET))


        def _parse_cta(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cta = _parse_cta(d.pop("cta", UNSET))


        def _parse_implementation(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        implementation = _parse_implementation(d.pop("implementation", UNSET))


        def _parse_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        url = _parse_url(d.pop("url", UNSET))


        def _parse_destination_api(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        destination_api = _parse_destination_api(d.pop("destinationApi", UNSET))


        categories = cast(list[str], d.pop("categories", UNSET))


        _implementation_data = d.pop("implementationData", UNSET)
        implementation_data: list[GetListingQualityResponse200ChannelsBookingDataOpportunitiesType0ItemImplementationDataItem] | Unset = UNSET
        if _implementation_data is not UNSET:
            implementation_data = []
            for implementation_data_item_data in _implementation_data:
                implementation_data_item = GetListingQualityResponse200ChannelsBookingDataOpportunitiesType0ItemImplementationDataItem.from_dict(implementation_data_item_data)



                implementation_data.append(implementation_data_item)


        get_listing_quality_response_200_channels_booking_data_opportunities_type_0_item = cls(
            opportunity_id=opportunity_id,
            title=title,
            description=description,
            instructions=instructions,
            cta=cta,
            implementation=implementation,
            url=url,
            destination_api=destination_api,
            categories=categories,
            implementation_data=implementation_data,
        )


        get_listing_quality_response_200_channels_booking_data_opportunities_type_0_item.additional_properties = d
        return get_listing_quality_response_200_channels_booking_data_opportunities_type_0_item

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
