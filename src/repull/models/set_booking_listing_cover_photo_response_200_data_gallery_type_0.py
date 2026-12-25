from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="SetBookingListingCoverPhotoResponse200DataGalleryType0")



@_attrs_define
class SetBookingListingCoverPhotoResponse200DataGalleryType0:
    """ 
        Attributes:
            order (list[str] | Unset): Photo ids in the order guests see them, main photo first.
            cover_photo_id (None | str | Unset):
            smart_ordering (bool | None | Unset): Whether Booking.com orders the photos itself. While it is on, a manual
                order is not shown; `PUT …/photos/order` turns it off.
     """

    order: list[str] | Unset = UNSET
    cover_photo_id: None | str | Unset = UNSET
    smart_ordering: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        order: list[str] | Unset = UNSET
        if not isinstance(self.order, Unset):
            order = self.order



        cover_photo_id: None | str | Unset
        if isinstance(self.cover_photo_id, Unset):
            cover_photo_id = UNSET
        else:
            cover_photo_id = self.cover_photo_id

        smart_ordering: bool | None | Unset
        if isinstance(self.smart_ordering, Unset):
            smart_ordering = UNSET
        else:
            smart_ordering = self.smart_ordering


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if order is not UNSET:
            field_dict["order"] = order
        if cover_photo_id is not UNSET:
            field_dict["coverPhotoId"] = cover_photo_id
        if smart_ordering is not UNSET:
            field_dict["smartOrdering"] = smart_ordering

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        order = cast(list[str], d.pop("order", UNSET))


        def _parse_cover_photo_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cover_photo_id = _parse_cover_photo_id(d.pop("coverPhotoId", UNSET))


        def _parse_smart_ordering(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        smart_ordering = _parse_smart_ordering(d.pop("smartOrdering", UNSET))


        set_booking_listing_cover_photo_response_200_data_gallery_type_0 = cls(
            order=order,
            cover_photo_id=cover_photo_id,
            smart_ordering=smart_ordering,
        )


        set_booking_listing_cover_photo_response_200_data_gallery_type_0.additional_properties = d
        return set_booking_listing_cover_photo_response_200_data_gallery_type_0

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
