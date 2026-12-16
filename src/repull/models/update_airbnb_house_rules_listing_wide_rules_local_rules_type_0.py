from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_airbnb_house_rules_listing_wide_rules_local_rules_type_0_types_item import UpdateAirbnbHouseRulesListingWideRulesLocalRulesType0TypesItem
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UpdateAirbnbHouseRulesListingWideRulesLocalRulesType0")



@_attrs_define
class UpdateAirbnbHouseRulesListingWideRulesLocalRulesType0:
    """ 
        Attributes:
            types (list[UpdateAirbnbHouseRulesListingWideRulesLocalRulesType0TypesItem] | Unset):
            description (None | str | Unset):
     """

    types: list[UpdateAirbnbHouseRulesListingWideRulesLocalRulesType0TypesItem] | Unset = UNSET
    description: None | str | Unset = UNSET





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
        types: list[UpdateAirbnbHouseRulesListingWideRulesLocalRulesType0TypesItem] | Unset = UNSET
        if _types is not UNSET:
            types = []
            for types_item_data in _types:
                types_item = UpdateAirbnbHouseRulesListingWideRulesLocalRulesType0TypesItem(types_item_data)



                types.append(types_item)


        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        update_airbnb_house_rules_listing_wide_rules_local_rules_type_0 = cls(
            types=types,
            description=description,
        )

        return update_airbnb_house_rules_listing_wide_rules_local_rules_type_0

