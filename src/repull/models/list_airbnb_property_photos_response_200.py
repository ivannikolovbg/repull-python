from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.import_notice import ImportNotice
  from ..models.list_airbnb_property_photos_response_200_photos_item import ListAirbnbPropertyPhotosResponse200PhotosItem





T = TypeVar("T", bound="ListAirbnbPropertyPhotosResponse200")



@_attrs_define
class ListAirbnbPropertyPhotosResponse200:
    """ 
        Attributes:
            property_id (str | Unset):
            photos (list[ListAirbnbPropertyPhotosResponse200PhotosItem] | Unset):
            import_notice (ImportNotice | Unset): Added to the body of every data read (reservations, conversations and
                messages, listings and properties, calendar, transactions and payouts, reviews, guests, inquiries, summaries —
                unified and per channel) while an import of a connected account in scope is still running: the first import
                after connecting, a room mapping or a reconnect. Lists, totals and counts in that response are not final — an
                item not imported yet is missing, not absent. A per-channel read is in scope of that channel's imports, and
                `?account_id=` narrows it to that account. The same response's `dataFreshness` says `reason: "importing"`. It
                disappears once the import completes (the `account.import.completed` webhook) or fails. Tell the user the import
                is still running; never present missing items as empty or totals as final.
     """

    property_id: str | Unset = UNSET
    photos: list[ListAirbnbPropertyPhotosResponse200PhotosItem] | Unset = UNSET
    import_notice: ImportNotice | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.import_notice import ImportNotice
        from ..models.list_airbnb_property_photos_response_200_photos_item import ListAirbnbPropertyPhotosResponse200PhotosItem
        property_id = self.property_id

        photos: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.photos, Unset):
            photos = []
            for photos_item_data in self.photos:
                photos_item = photos_item_data.to_dict()
                photos.append(photos_item)



        import_notice: dict[str, Any] | Unset = UNSET
        if not isinstance(self.import_notice, Unset):
            import_notice = self.import_notice.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if property_id is not UNSET:
            field_dict["propertyId"] = property_id
        if photos is not UNSET:
            field_dict["photos"] = photos
        if import_notice is not UNSET:
            field_dict["importNotice"] = import_notice

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.import_notice import ImportNotice
        from ..models.list_airbnb_property_photos_response_200_photos_item import ListAirbnbPropertyPhotosResponse200PhotosItem
        d = dict(src_dict)
        property_id = d.pop("propertyId", UNSET)

        _photos = d.pop("photos", UNSET)
        photos: list[ListAirbnbPropertyPhotosResponse200PhotosItem] | Unset = UNSET
        if _photos is not UNSET:
            photos = []
            for photos_item_data in _photos:
                photos_item = ListAirbnbPropertyPhotosResponse200PhotosItem.from_dict(photos_item_data)



                photos.append(photos_item)


        _import_notice = d.pop("importNotice", UNSET)
        import_notice: ImportNotice | Unset
        if isinstance(_import_notice,  Unset):
            import_notice = UNSET
        else:
            import_notice = ImportNotice.from_dict(_import_notice)




        list_airbnb_property_photos_response_200 = cls(
            property_id=property_id,
            photos=photos,
            import_notice=import_notice,
        )


        list_airbnb_property_photos_response_200.additional_properties = d
        return list_airbnb_property_photos_response_200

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
