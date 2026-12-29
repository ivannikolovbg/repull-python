from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_airbnb_property_body_cancellation_short_stay_policy import UpdateAirbnbPropertyBodyCancellationShortStayPolicy
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_airbnb_property_body_cancellation_non_refundable import UpdateAirbnbPropertyBodyCancellationNonRefundable





T = TypeVar("T", bound="UpdateAirbnbPropertyBodyCancellation")



@_attrs_define
class UpdateAirbnbPropertyBodyCancellation:
    """ 
        Attributes:
            short_stay_policy (UpdateAirbnbPropertyBodyCancellationShortStayPolicy | Unset): A short name or Airbnb's id:
                `limited` = CANCEL_FIRM_14, `firm` = CANCEL_BETTER_STRICT_WITH_GRACE_PERIOD. Only a policy in the property's
                `attributes.cancellation.eligibleShortStayPolicies` is accepted; any other is `422 invalid_params` with
                `valid_values`, and nothing is written. Example: limited.
            long_stay_policy (None | str | Unset): Airbnb's long-stay (28+ nights) policy id: CANCEL_LONG_TERM_FAIR or
                CANCEL_LONG_TERM_WITH_GRACE_PERIOD. Example: CANCEL_LONG_TERM_FAIR.
            non_refundable (UpdateAirbnbPropertyBodyCancellationNonRefundable | Unset):
     """

    short_stay_policy: UpdateAirbnbPropertyBodyCancellationShortStayPolicy | Unset = UNSET
    long_stay_policy: None | str | Unset = UNSET
    non_refundable: UpdateAirbnbPropertyBodyCancellationNonRefundable | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_airbnb_property_body_cancellation_non_refundable import UpdateAirbnbPropertyBodyCancellationNonRefundable
        short_stay_policy: str | Unset = UNSET
        if not isinstance(self.short_stay_policy, Unset):
            short_stay_policy = self.short_stay_policy.value


        long_stay_policy: None | str | Unset
        if isinstance(self.long_stay_policy, Unset):
            long_stay_policy = UNSET
        else:
            long_stay_policy = self.long_stay_policy

        non_refundable: dict[str, Any] | Unset = UNSET
        if not isinstance(self.non_refundable, Unset):
            non_refundable = self.non_refundable.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if short_stay_policy is not UNSET:
            field_dict["shortStayPolicy"] = short_stay_policy
        if long_stay_policy is not UNSET:
            field_dict["longStayPolicy"] = long_stay_policy
        if non_refundable is not UNSET:
            field_dict["nonRefundable"] = non_refundable

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_airbnb_property_body_cancellation_non_refundable import UpdateAirbnbPropertyBodyCancellationNonRefundable
        d = dict(src_dict)
        _short_stay_policy = d.pop("shortStayPolicy", UNSET)
        short_stay_policy: UpdateAirbnbPropertyBodyCancellationShortStayPolicy | Unset
        if isinstance(_short_stay_policy,  Unset):
            short_stay_policy = UNSET
        else:
            short_stay_policy = UpdateAirbnbPropertyBodyCancellationShortStayPolicy(_short_stay_policy)




        def _parse_long_stay_policy(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        long_stay_policy = _parse_long_stay_policy(d.pop("longStayPolicy", UNSET))


        _non_refundable = d.pop("nonRefundable", UNSET)
        non_refundable: UpdateAirbnbPropertyBodyCancellationNonRefundable | Unset
        if isinstance(_non_refundable,  Unset):
            non_refundable = UNSET
        else:
            non_refundable = UpdateAirbnbPropertyBodyCancellationNonRefundable.from_dict(_non_refundable)




        update_airbnb_property_body_cancellation = cls(
            short_stay_policy=short_stay_policy,
            long_stay_policy=long_stay_policy,
            non_refundable=non_refundable,
        )


        update_airbnb_property_body_cancellation.additional_properties = d
        return update_airbnb_property_body_cancellation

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
