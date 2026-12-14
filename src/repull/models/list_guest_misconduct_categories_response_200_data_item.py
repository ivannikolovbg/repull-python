from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.list_guest_misconduct_categories_response_200_data_item_additional_fields_item import ListGuestMisconductCategoriesResponse200DataItemAdditionalFieldsItem
  from ..models.list_guest_misconduct_categories_response_200_data_item_subcategories_item import ListGuestMisconductCategoriesResponse200DataItemSubcategoriesItem





T = TypeVar("T", bound="ListGuestMisconductCategoriesResponse200DataItem")



@_attrs_define
class ListGuestMisconductCategoriesResponse200DataItem:
    """ 
        Attributes:
            id (str): Send it as `categoryId`. Example: 3.
            title (None | str):  Example: Property damage.
            subcategories (list[ListGuestMisconductCategoriesResponse200DataItemSubcategoriesItem]):
            additional_fields (list[ListGuestMisconductCategoriesResponse200DataItemAdditionalFieldsItem]): Extra fields
                this category takes, as Booking.com describes them: `name`, `type`, `description` and, for a choice,
                `possibleValues` (`value`, `description`).
     """

    id: str
    title: None | str
    subcategories: list[ListGuestMisconductCategoriesResponse200DataItemSubcategoriesItem]
    additional_fields: list[ListGuestMisconductCategoriesResponse200DataItemAdditionalFieldsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.list_guest_misconduct_categories_response_200_data_item_additional_fields_item import ListGuestMisconductCategoriesResponse200DataItemAdditionalFieldsItem
        from ..models.list_guest_misconduct_categories_response_200_data_item_subcategories_item import ListGuestMisconductCategoriesResponse200DataItemSubcategoriesItem
        id = self.id

        title: None | str
        title = self.title

        subcategories = []
        for subcategories_item_data in self.subcategories:
            subcategories_item = subcategories_item_data.to_dict()
            subcategories.append(subcategories_item)



        additional_fields = []
        for additional_fields_item_data in self.additional_fields:
            additional_fields_item = additional_fields_item_data.to_dict()
            additional_fields.append(additional_fields_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "title": title,
            "subcategories": subcategories,
            "additionalFields": additional_fields,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_guest_misconduct_categories_response_200_data_item_additional_fields_item import ListGuestMisconductCategoriesResponse200DataItemAdditionalFieldsItem
        from ..models.list_guest_misconduct_categories_response_200_data_item_subcategories_item import ListGuestMisconductCategoriesResponse200DataItemSubcategoriesItem
        d = dict(src_dict)
        id = d.pop("id")

        def _parse_title(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        title = _parse_title(d.pop("title"))


        subcategories = []
        _subcategories = d.pop("subcategories")
        for subcategories_item_data in (_subcategories):
            subcategories_item = ListGuestMisconductCategoriesResponse200DataItemSubcategoriesItem.from_dict(subcategories_item_data)



            subcategories.append(subcategories_item)


        additional_fields = []
        _additional_fields = d.pop("additionalFields")
        for additional_fields_item_data in (_additional_fields):
            additional_fields_item = ListGuestMisconductCategoriesResponse200DataItemAdditionalFieldsItem.from_dict(additional_fields_item_data)



            additional_fields.append(additional_fields_item)


        list_guest_misconduct_categories_response_200_data_item = cls(
            id=id,
            title=title,
            subcategories=subcategories,
            additional_fields=additional_fields,
        )


        list_guest_misconduct_categories_response_200_data_item.additional_properties = d
        return list_guest_misconduct_categories_response_200_data_item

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
