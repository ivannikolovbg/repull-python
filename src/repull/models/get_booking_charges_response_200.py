from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_booking_charges_response_200_data import GetBookingChargesResponse200Data
  from ..models.get_booking_charges_response_200_errors_item import GetBookingChargesResponse200ErrorsItem
  from ..models.get_booking_charges_response_200_meta import GetBookingChargesResponse200Meta
  from ..models.get_booking_charges_response_200_warnings_item import GetBookingChargesResponse200WarningsItem





T = TypeVar("T", bound="GetBookingChargesResponse200")



@_attrs_define
class GetBookingChargesResponse200:
    """ 
        Attributes:
            errors (list[GetBookingChargesResponse200ErrorsItem]): Booking.com's errors for the read. Empty on a successful
                read.
            warnings (list[GetBookingChargesResponse200WarningsItem]): Booking.com's warnings for the read, usually empty.
            data (GetBookingChargesResponse200Data):
            meta (GetBookingChargesResponse200Meta | Unset): Booking.com's request metadata (`ruid`, its request id).
     """

    errors: list[GetBookingChargesResponse200ErrorsItem]
    warnings: list[GetBookingChargesResponse200WarningsItem]
    data: GetBookingChargesResponse200Data
    meta: GetBookingChargesResponse200Meta | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_booking_charges_response_200_data import GetBookingChargesResponse200Data
        from ..models.get_booking_charges_response_200_errors_item import GetBookingChargesResponse200ErrorsItem
        from ..models.get_booking_charges_response_200_meta import GetBookingChargesResponse200Meta
        from ..models.get_booking_charges_response_200_warnings_item import GetBookingChargesResponse200WarningsItem
        errors = []
        for errors_item_data in self.errors:
            errors_item = errors_item_data.to_dict()
            errors.append(errors_item)



        warnings = []
        for warnings_item_data in self.warnings:
            warnings_item = warnings_item_data.to_dict()
            warnings.append(warnings_item)



        data = self.data.to_dict()

        meta: dict[str, Any] | Unset = UNSET
        if not isinstance(self.meta, Unset):
            meta = self.meta.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "errors": errors,
            "warnings": warnings,
            "data": data,
        })
        if meta is not UNSET:
            field_dict["meta"] = meta

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_booking_charges_response_200_data import GetBookingChargesResponse200Data
        from ..models.get_booking_charges_response_200_errors_item import GetBookingChargesResponse200ErrorsItem
        from ..models.get_booking_charges_response_200_meta import GetBookingChargesResponse200Meta
        from ..models.get_booking_charges_response_200_warnings_item import GetBookingChargesResponse200WarningsItem
        d = dict(src_dict)
        errors = []
        _errors = d.pop("errors")
        for errors_item_data in (_errors):
            errors_item = GetBookingChargesResponse200ErrorsItem.from_dict(errors_item_data)



            errors.append(errors_item)


        warnings = []
        _warnings = d.pop("warnings")
        for warnings_item_data in (_warnings):
            warnings_item = GetBookingChargesResponse200WarningsItem.from_dict(warnings_item_data)



            warnings.append(warnings_item)


        data = GetBookingChargesResponse200Data.from_dict(d.pop("data"))




        _meta = d.pop("meta", UNSET)
        meta: GetBookingChargesResponse200Meta | Unset
        if isinstance(_meta,  Unset):
            meta = UNSET
        else:
            meta = GetBookingChargesResponse200Meta.from_dict(_meta)




        get_booking_charges_response_200 = cls(
            errors=errors,
            warnings=warnings,
            data=data,
            meta=meta,
        )


        get_booking_charges_response_200.additional_properties = d
        return get_booking_charges_response_200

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
