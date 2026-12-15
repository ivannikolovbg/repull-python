from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_airbnb_property_response_200_applied_to import UpdateAirbnbPropertyResponse200AppliedTo
  from ..models.update_airbnb_property_response_200_property_type_0 import UpdateAirbnbPropertyResponse200PropertyType0
  from ..models.update_airbnb_property_response_200_warnings_item import UpdateAirbnbPropertyResponse200WarningsItem





T = TypeVar("T", bound="UpdateAirbnbPropertyResponse200")



@_attrs_define
class UpdateAirbnbPropertyResponse200:
    """ 
        Attributes:
            property_id (str | Unset):
            applied_to (UpdateAirbnbPropertyResponse200AppliedTo | Unset):
            warnings (list[UpdateAirbnbPropertyResponse200WarningsItem] | Unset):
            property_ (None | Unset | UpdateAirbnbPropertyResponse200PropertyType0):
     """

    property_id: str | Unset = UNSET
    applied_to: UpdateAirbnbPropertyResponse200AppliedTo | Unset = UNSET
    warnings: list[UpdateAirbnbPropertyResponse200WarningsItem] | Unset = UNSET
    property_: None | Unset | UpdateAirbnbPropertyResponse200PropertyType0 = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_airbnb_property_response_200_applied_to import UpdateAirbnbPropertyResponse200AppliedTo
        from ..models.update_airbnb_property_response_200_property_type_0 import UpdateAirbnbPropertyResponse200PropertyType0
        from ..models.update_airbnb_property_response_200_warnings_item import UpdateAirbnbPropertyResponse200WarningsItem
        property_id = self.property_id

        applied_to: dict[str, Any] | Unset = UNSET
        if not isinstance(self.applied_to, Unset):
            applied_to = self.applied_to.to_dict()

        warnings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.warnings, Unset):
            warnings = []
            for warnings_item_data in self.warnings:
                warnings_item = warnings_item_data.to_dict()
                warnings.append(warnings_item)



        property_: dict[str, Any] | None | Unset
        if isinstance(self.property_, Unset):
            property_ = UNSET
        elif isinstance(self.property_, UpdateAirbnbPropertyResponse200PropertyType0):
            property_ = self.property_.to_dict()
        else:
            property_ = self.property_


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if property_id is not UNSET:
            field_dict["propertyId"] = property_id
        if applied_to is not UNSET:
            field_dict["appliedTo"] = applied_to
        if warnings is not UNSET:
            field_dict["warnings"] = warnings
        if property_ is not UNSET:
            field_dict["property"] = property_

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_airbnb_property_response_200_applied_to import UpdateAirbnbPropertyResponse200AppliedTo
        from ..models.update_airbnb_property_response_200_property_type_0 import UpdateAirbnbPropertyResponse200PropertyType0
        from ..models.update_airbnb_property_response_200_warnings_item import UpdateAirbnbPropertyResponse200WarningsItem
        d = dict(src_dict)
        property_id = d.pop("propertyId", UNSET)

        _applied_to = d.pop("appliedTo", UNSET)
        applied_to: UpdateAirbnbPropertyResponse200AppliedTo | Unset
        if isinstance(_applied_to,  Unset):
            applied_to = UNSET
        else:
            applied_to = UpdateAirbnbPropertyResponse200AppliedTo.from_dict(_applied_to)




        _warnings = d.pop("warnings", UNSET)
        warnings: list[UpdateAirbnbPropertyResponse200WarningsItem] | Unset = UNSET
        if _warnings is not UNSET:
            warnings = []
            for warnings_item_data in _warnings:
                warnings_item = UpdateAirbnbPropertyResponse200WarningsItem.from_dict(warnings_item_data)



                warnings.append(warnings_item)


        def _parse_property_(data: object) -> None | Unset | UpdateAirbnbPropertyResponse200PropertyType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                property_type_0 = UpdateAirbnbPropertyResponse200PropertyType0.from_dict(data)



                return property_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateAirbnbPropertyResponse200PropertyType0, data)

        property_ = _parse_property_(d.pop("property", UNSET))


        update_airbnb_property_response_200 = cls(
            property_id=property_id,
            applied_to=applied_to,
            warnings=warnings,
            property_=property_,
        )


        update_airbnb_property_response_200.additional_properties = d
        return update_airbnb_property_response_200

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
