from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_airbnb_house_rules_response_200_type_0_data_local_rules_type_0_types_item import UpdateAirbnbHouseRulesResponse200Type0DataLocalRulesType0TypesItem
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UpdateAirbnbHouseRulesResponse200Type0DataLocalRulesType0")



@_attrs_define
class UpdateAirbnbHouseRulesResponse200Type0DataLocalRulesType0:
    """ Rules set by a homeowners association or the local government, including any fines. `null` when the listing has
    none.

        Attributes:
            types (list[UpdateAirbnbHouseRulesResponse200Type0DataLocalRulesType0TypesItem] | Unset):
            description (None | str | Unset):
     """

    types: list[UpdateAirbnbHouseRulesResponse200Type0DataLocalRulesType0TypesItem] | Unset = UNSET
    description: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        types: list[str] | Unset = UNSET
        if not isinstance(self.types, Unset):
            types = []
            for types_item_data in self.types:
                types_item = types_item_data.value
                types.append(types_item)



        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if types is not UNSET:
            field_dict["types"] = types
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _types = d.pop("types", UNSET)
        types: list[UpdateAirbnbHouseRulesResponse200Type0DataLocalRulesType0TypesItem] | Unset = UNSET
        if _types is not UNSET:
            types = []
            for types_item_data in _types:
                types_item = UpdateAirbnbHouseRulesResponse200Type0DataLocalRulesType0TypesItem(types_item_data)



                types.append(types_item)


        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        update_airbnb_house_rules_response_200_type_0_data_local_rules_type_0 = cls(
            types=types,
            description=description,
        )


        update_airbnb_house_rules_response_200_type_0_data_local_rules_type_0.additional_properties = d
        return update_airbnb_house_rules_response_200_type_0_data_local_rules_type_0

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
