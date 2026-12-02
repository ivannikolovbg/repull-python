from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.expedia_create_property_request_property_check_in_out_self_check_in import ExpediaCreatePropertyRequestPropertyCheckInOutSelfCheckIn
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ExpediaCreatePropertyRequestPropertyCheckInOut")



@_attrs_define
class ExpediaCreatePropertyRequestPropertyCheckInOut:
    """ 
        Attributes:
            check_in_from (str | Unset):  Example: 16:00.
            check_in_until (None | str | Unset): Omit or null for no end time. Example: 23:00.
            check_out_by (str | Unset):  Example: 11:00.
            self_check_in (ExpediaCreatePropertyRequestPropertyCheckInOutSelfCheckIn | Unset):
            front_desk (bool | Unset):
            minimum_age (int | Unset):  Example: 25.
     """

    check_in_from: str | Unset = UNSET
    check_in_until: None | str | Unset = UNSET
    check_out_by: str | Unset = UNSET
    self_check_in: ExpediaCreatePropertyRequestPropertyCheckInOutSelfCheckIn | Unset = UNSET
    front_desk: bool | Unset = UNSET
    minimum_age: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        check_in_from = self.check_in_from

        check_in_until: None | str | Unset
        if isinstance(self.check_in_until, Unset):
            check_in_until = UNSET
        else:
            check_in_until = self.check_in_until

        check_out_by = self.check_out_by

        self_check_in: str | Unset = UNSET
        if not isinstance(self.self_check_in, Unset):
            self_check_in = self.self_check_in.value


        front_desk = self.front_desk

        minimum_age = self.minimum_age


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if check_in_from is not UNSET:
            field_dict["checkInFrom"] = check_in_from
        if check_in_until is not UNSET:
            field_dict["checkInUntil"] = check_in_until
        if check_out_by is not UNSET:
            field_dict["checkOutBy"] = check_out_by
        if self_check_in is not UNSET:
            field_dict["selfCheckIn"] = self_check_in
        if front_desk is not UNSET:
            field_dict["frontDesk"] = front_desk
        if minimum_age is not UNSET:
            field_dict["minimumAge"] = minimum_age

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        check_in_from = d.pop("checkInFrom", UNSET)

        def _parse_check_in_until(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        check_in_until = _parse_check_in_until(d.pop("checkInUntil", UNSET))


        check_out_by = d.pop("checkOutBy", UNSET)

        _self_check_in = d.pop("selfCheckIn", UNSET)
        self_check_in: ExpediaCreatePropertyRequestPropertyCheckInOutSelfCheckIn | Unset
        if isinstance(_self_check_in,  Unset):
            self_check_in = UNSET
        else:
            self_check_in = ExpediaCreatePropertyRequestPropertyCheckInOutSelfCheckIn(_self_check_in)




        front_desk = d.pop("frontDesk", UNSET)

        minimum_age = d.pop("minimumAge", UNSET)

        expedia_create_property_request_property_check_in_out = cls(
            check_in_from=check_in_from,
            check_in_until=check_in_until,
            check_out_by=check_out_by,
            self_check_in=self_check_in,
            front_desk=front_desk,
            minimum_age=minimum_age,
        )


        expedia_create_property_request_property_check_in_out.additional_properties = d
        return expedia_create_property_request_property_check_in_out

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
