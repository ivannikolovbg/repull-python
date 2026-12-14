from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.list_guest_misconduct_categories_response_200_data_item import ListGuestMisconductCategoriesResponse200DataItem





T = TypeVar("T", bound="ListGuestMisconductCategoriesResponse200")



@_attrs_define
class ListGuestMisconductCategoriesResponse200:
    """ 
        Attributes:
            data (list[ListGuestMisconductCategoriesResponse200DataItem]):
            fetched_at (datetime.datetime | None): When the list was read from Booking.com.
     """

    data: list[ListGuestMisconductCategoriesResponse200DataItem]
    fetched_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.list_guest_misconduct_categories_response_200_data_item import ListGuestMisconductCategoriesResponse200DataItem
        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)



        fetched_at: None | str
        if isinstance(self.fetched_at, datetime.datetime):
            fetched_at = self.fetched_at.isoformat()
        else:
            fetched_at = self.fetched_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "data": data,
            "fetchedAt": fetched_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_guest_misconduct_categories_response_200_data_item import ListGuestMisconductCategoriesResponse200DataItem
        d = dict(src_dict)
        data = []
        _data = d.pop("data")
        for data_item_data in (_data):
            data_item = ListGuestMisconductCategoriesResponse200DataItem.from_dict(data_item_data)



            data.append(data_item)


        def _parse_fetched_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                fetched_at_type_0 = isoparse(data)



                return fetched_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        fetched_at = _parse_fetched_at(d.pop("fetchedAt"))


        list_guest_misconduct_categories_response_200 = cls(
            data=data,
            fetched_at=fetched_at,
        )


        list_guest_misconduct_categories_response_200.additional_properties = d
        return list_guest_misconduct_categories_response_200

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
