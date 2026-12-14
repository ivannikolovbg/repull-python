from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.list_guest_misconduct_categories_response_200_data_item_additional_fields_item_possible_values_item import ListGuestMisconductCategoriesResponse200DataItemAdditionalFieldsItemPossibleValuesItem





T = TypeVar("T", bound="ListGuestMisconductCategoriesResponse200DataItemAdditionalFieldsItem")



@_attrs_define
class ListGuestMisconductCategoriesResponse200DataItemAdditionalFieldsItem:
    """ 
        Attributes:
            name (str | Unset):  Example: damage_type.
            type_ (str | Unset):  Example: enum.
            description (None | str | Unset):
            possible_values (list[ListGuestMisconductCategoriesResponse200DataItemAdditionalFieldsItemPossibleValuesItem] |
                Unset):
     """

    name: str | Unset = UNSET
    type_: str | Unset = UNSET
    description: None | str | Unset = UNSET
    possible_values: list[ListGuestMisconductCategoriesResponse200DataItemAdditionalFieldsItemPossibleValuesItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.list_guest_misconduct_categories_response_200_data_item_additional_fields_item_possible_values_item import ListGuestMisconductCategoriesResponse200DataItemAdditionalFieldsItemPossibleValuesItem
        name = self.name

        type_ = self.type_

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        possible_values: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.possible_values, Unset):
            possible_values = []
            for possible_values_item_data in self.possible_values:
                possible_values_item = possible_values_item_data.to_dict()
                possible_values.append(possible_values_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if name is not UNSET:
            field_dict["name"] = name
        if type_ is not UNSET:
            field_dict["type"] = type_
        if description is not UNSET:
            field_dict["description"] = description
        if possible_values is not UNSET:
            field_dict["possibleValues"] = possible_values

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_guest_misconduct_categories_response_200_data_item_additional_fields_item_possible_values_item import ListGuestMisconductCategoriesResponse200DataItemAdditionalFieldsItemPossibleValuesItem
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        type_ = d.pop("type", UNSET)

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        _possible_values = d.pop("possibleValues", UNSET)
        possible_values: list[ListGuestMisconductCategoriesResponse200DataItemAdditionalFieldsItemPossibleValuesItem] | Unset = UNSET
        if _possible_values is not UNSET:
            possible_values = []
            for possible_values_item_data in _possible_values:
                possible_values_item = ListGuestMisconductCategoriesResponse200DataItemAdditionalFieldsItemPossibleValuesItem.from_dict(possible_values_item_data)



                possible_values.append(possible_values_item)


        list_guest_misconduct_categories_response_200_data_item_additional_fields_item = cls(
            name=name,
            type_=type_,
            description=description,
            possible_values=possible_values,
        )


        list_guest_misconduct_categories_response_200_data_item_additional_fields_item.additional_properties = d
        return list_guest_misconduct_categories_response_200_data_item_additional_fields_item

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
