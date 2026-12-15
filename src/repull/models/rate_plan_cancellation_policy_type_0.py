from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.rate_plan_cancellation_policy_type_0_code_type_1 import RatePlanCancellationPolicyType0CodeType1
from ..models.rate_plan_cancellation_policy_type_0_code_type_2_type_1 import RatePlanCancellationPolicyType0CodeType2Type1
from ..models.rate_plan_cancellation_policy_type_0_code_type_3_type_1 import RatePlanCancellationPolicyType0CodeType3Type1
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="RatePlanCancellationPolicyType0")



@_attrs_define
class RatePlanCancellationPolicyType0:
    """ 
        Attributes:
            code (None | RatePlanCancellationPolicyType0CodeType1 | RatePlanCancellationPolicyType0CodeType2Type1 |
                RatePlanCancellationPolicyType0CodeType3Type1 | Unset):
            booking_policy_id (None | str | Unset):
            booking_policy_code (int | None | Unset):
     """

    code: None | RatePlanCancellationPolicyType0CodeType1 | RatePlanCancellationPolicyType0CodeType2Type1 | RatePlanCancellationPolicyType0CodeType3Type1 | Unset = UNSET
    booking_policy_id: None | str | Unset = UNSET
    booking_policy_code: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        elif isinstance(self.code, RatePlanCancellationPolicyType0CodeType1):
            code = self.code.value
        elif isinstance(self.code, RatePlanCancellationPolicyType0CodeType2Type1):
            code = self.code.value
        elif isinstance(self.code, RatePlanCancellationPolicyType0CodeType3Type1):
            code = self.code.value
        else:
            code = self.code

        booking_policy_id: None | str | Unset
        if isinstance(self.booking_policy_id, Unset):
            booking_policy_id = UNSET
        else:
            booking_policy_id = self.booking_policy_id

        booking_policy_code: int | None | Unset
        if isinstance(self.booking_policy_code, Unset):
            booking_policy_code = UNSET
        else:
            booking_policy_code = self.booking_policy_code


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if code is not UNSET:
            field_dict["code"] = code
        if booking_policy_id is not UNSET:
            field_dict["bookingPolicyId"] = booking_policy_id
        if booking_policy_code is not UNSET:
            field_dict["bookingPolicyCode"] = booking_policy_code

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_code(data: object) -> None | RatePlanCancellationPolicyType0CodeType1 | RatePlanCancellationPolicyType0CodeType2Type1 | RatePlanCancellationPolicyType0CodeType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                code_type_1 = RatePlanCancellationPolicyType0CodeType1(data)



                return code_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                code_type_2_type_1 = RatePlanCancellationPolicyType0CodeType2Type1(data)



                return code_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                code_type_3_type_1 = RatePlanCancellationPolicyType0CodeType3Type1(data)



                return code_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RatePlanCancellationPolicyType0CodeType1 | RatePlanCancellationPolicyType0CodeType2Type1 | RatePlanCancellationPolicyType0CodeType3Type1 | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        def _parse_booking_policy_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        booking_policy_id = _parse_booking_policy_id(d.pop("bookingPolicyId", UNSET))


        def _parse_booking_policy_code(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        booking_policy_code = _parse_booking_policy_code(d.pop("bookingPolicyCode", UNSET))


        rate_plan_cancellation_policy_type_0 = cls(
            code=code,
            booking_policy_id=booking_policy_id,
            booking_policy_code=booking_policy_code,
        )


        rate_plan_cancellation_policy_type_0.additional_properties = d
        return rate_plan_cancellation_policy_type_0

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
