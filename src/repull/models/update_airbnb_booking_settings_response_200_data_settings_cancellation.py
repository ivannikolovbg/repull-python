from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_airbnb_booking_settings_response_200_data_settings_cancellation_short_stay_policy_type_1 import UpdateAirbnbBookingSettingsResponse200DataSettingsCancellationShortStayPolicyType1
from ..models.update_airbnb_booking_settings_response_200_data_settings_cancellation_short_stay_policy_type_2_type_1 import UpdateAirbnbBookingSettingsResponse200DataSettingsCancellationShortStayPolicyType2Type1
from ..models.update_airbnb_booking_settings_response_200_data_settings_cancellation_short_stay_policy_type_3_type_1 import UpdateAirbnbBookingSettingsResponse200DataSettingsCancellationShortStayPolicyType3Type1
from typing import cast

if TYPE_CHECKING:
  from ..models.update_airbnb_booking_settings_response_200_data_settings_cancellation_eligible_policies_type_0_item import UpdateAirbnbBookingSettingsResponse200DataSettingsCancellationEligiblePoliciesType0Item
  from ..models.update_airbnb_booking_settings_response_200_data_settings_cancellation_non_refundable import UpdateAirbnbBookingSettingsResponse200DataSettingsCancellationNonRefundable





T = TypeVar("T", bound="UpdateAirbnbBookingSettingsResponse200DataSettingsCancellation")



@_attrs_define
class UpdateAirbnbBookingSettingsResponse200DataSettingsCancellation:
    """ 
        Attributes:
            short_stay_policy (None | UpdateAirbnbBookingSettingsResponse200DataSettingsCancellationShortStayPolicyType1 |
                UpdateAirbnbBookingSettingsResponse200DataSettingsCancellationShortStayPolicyType2Type1 |
                UpdateAirbnbBookingSettingsResponse200DataSettingsCancellationShortStayPolicyType3Type1): Policy for stays under
                28 nights, by Repull's short name: `flexible` (CANCEL_FLEXIBLE), `moderate` (CANCEL_MODERATE), `limited`
                (CANCEL_FIRM_14, Airbnb's Limited), `firm` (CANCEL_BETTER_STRICT_WITH_GRACE_PERIOD, Airbnb's Firm), `strict`
                (CANCEL_STRICT_14_WITH_GRACE_PERIOD) and `super_strict` (CANCEL_SUPER_STRICT_30/60) — the last two only where
                already in use. `null` for an id Repull has no name for; `shortStayPolicyId` still carries it.
            short_stay_policy_id (None | str): Airbnb's id for the short-stay policy. Example: CANCEL_MODERATE.
            long_stay_policy (None | str): Airbnb's long-term-stay policy id, for stays of 28+ nights:
                `CANCEL_LONG_TERM_FAIR` or `CANCEL_LONG_TERM_WITH_GRACE_PERIOD`. Example: CANCEL_LONG_TERM_WITH_GRACE_PERIOD.
            non_refundable (UpdateAirbnbBookingSettingsResponse200DataSettingsCancellationNonRefundable):
            eligible_policies (list[UpdateAirbnbBookingSettingsResponse200DataSettingsCancellationEligiblePoliciesType0Item]
                | None): The policies Airbnb lets this listing use, as Airbnb reports them. A write of any other is refused with
                `422`. The non-refundable option is not listed: Airbnb offers it on top of the short-stay policy, so it is set
                and read with `nonRefundable`. `null` until the listing is next synced after this field shipped (Dec 2026); the
                write still checks with Airbnb live.
     """

    short_stay_policy: None | UpdateAirbnbBookingSettingsResponse200DataSettingsCancellationShortStayPolicyType1 | UpdateAirbnbBookingSettingsResponse200DataSettingsCancellationShortStayPolicyType2Type1 | UpdateAirbnbBookingSettingsResponse200DataSettingsCancellationShortStayPolicyType3Type1
    short_stay_policy_id: None | str
    long_stay_policy: None | str
    non_refundable: UpdateAirbnbBookingSettingsResponse200DataSettingsCancellationNonRefundable
    eligible_policies: list[UpdateAirbnbBookingSettingsResponse200DataSettingsCancellationEligiblePoliciesType0Item] | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_airbnb_booking_settings_response_200_data_settings_cancellation_eligible_policies_type_0_item import UpdateAirbnbBookingSettingsResponse200DataSettingsCancellationEligiblePoliciesType0Item
        from ..models.update_airbnb_booking_settings_response_200_data_settings_cancellation_non_refundable import UpdateAirbnbBookingSettingsResponse200DataSettingsCancellationNonRefundable
        short_stay_policy: None | str
        if isinstance(self.short_stay_policy, UpdateAirbnbBookingSettingsResponse200DataSettingsCancellationShortStayPolicyType1):
            short_stay_policy = self.short_stay_policy.value
        elif isinstance(self.short_stay_policy, UpdateAirbnbBookingSettingsResponse200DataSettingsCancellationShortStayPolicyType2Type1):
            short_stay_policy = self.short_stay_policy.value
        elif isinstance(self.short_stay_policy, UpdateAirbnbBookingSettingsResponse200DataSettingsCancellationShortStayPolicyType3Type1):
            short_stay_policy = self.short_stay_policy.value
        else:
            short_stay_policy = self.short_stay_policy

        short_stay_policy_id: None | str
        short_stay_policy_id = self.short_stay_policy_id

        long_stay_policy: None | str
        long_stay_policy = self.long_stay_policy

        non_refundable = self.non_refundable.to_dict()

        eligible_policies: list[dict[str, Any]] | None
        if isinstance(self.eligible_policies, list):
            eligible_policies = []
            for eligible_policies_type_0_item_data in self.eligible_policies:
                eligible_policies_type_0_item = eligible_policies_type_0_item_data.to_dict()
                eligible_policies.append(eligible_policies_type_0_item)


        else:
            eligible_policies = self.eligible_policies


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "shortStayPolicy": short_stay_policy,
            "shortStayPolicyId": short_stay_policy_id,
            "longStayPolicy": long_stay_policy,
            "nonRefundable": non_refundable,
            "eligiblePolicies": eligible_policies,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_airbnb_booking_settings_response_200_data_settings_cancellation_eligible_policies_type_0_item import UpdateAirbnbBookingSettingsResponse200DataSettingsCancellationEligiblePoliciesType0Item
        from ..models.update_airbnb_booking_settings_response_200_data_settings_cancellation_non_refundable import UpdateAirbnbBookingSettingsResponse200DataSettingsCancellationNonRefundable
        d = dict(src_dict)
        def _parse_short_stay_policy(data: object) -> None | UpdateAirbnbBookingSettingsResponse200DataSettingsCancellationShortStayPolicyType1 | UpdateAirbnbBookingSettingsResponse200DataSettingsCancellationShortStayPolicyType2Type1 | UpdateAirbnbBookingSettingsResponse200DataSettingsCancellationShortStayPolicyType3Type1:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                short_stay_policy_type_1 = UpdateAirbnbBookingSettingsResponse200DataSettingsCancellationShortStayPolicyType1(data)



                return short_stay_policy_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                short_stay_policy_type_2_type_1 = UpdateAirbnbBookingSettingsResponse200DataSettingsCancellationShortStayPolicyType2Type1(data)



                return short_stay_policy_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                short_stay_policy_type_3_type_1 = UpdateAirbnbBookingSettingsResponse200DataSettingsCancellationShortStayPolicyType3Type1(data)



                return short_stay_policy_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UpdateAirbnbBookingSettingsResponse200DataSettingsCancellationShortStayPolicyType1 | UpdateAirbnbBookingSettingsResponse200DataSettingsCancellationShortStayPolicyType2Type1 | UpdateAirbnbBookingSettingsResponse200DataSettingsCancellationShortStayPolicyType3Type1, data)

        short_stay_policy = _parse_short_stay_policy(d.pop("shortStayPolicy"))


        def _parse_short_stay_policy_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        short_stay_policy_id = _parse_short_stay_policy_id(d.pop("shortStayPolicyId"))


        def _parse_long_stay_policy(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        long_stay_policy = _parse_long_stay_policy(d.pop("longStayPolicy"))


        non_refundable = UpdateAirbnbBookingSettingsResponse200DataSettingsCancellationNonRefundable.from_dict(d.pop("nonRefundable"))




        def _parse_eligible_policies(data: object) -> list[UpdateAirbnbBookingSettingsResponse200DataSettingsCancellationEligiblePoliciesType0Item] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                eligible_policies_type_0 = []
                _eligible_policies_type_0 = data
                for eligible_policies_type_0_item_data in (_eligible_policies_type_0):
                    eligible_policies_type_0_item = UpdateAirbnbBookingSettingsResponse200DataSettingsCancellationEligiblePoliciesType0Item.from_dict(eligible_policies_type_0_item_data)



                    eligible_policies_type_0.append(eligible_policies_type_0_item)

                return eligible_policies_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UpdateAirbnbBookingSettingsResponse200DataSettingsCancellationEligiblePoliciesType0Item] | None, data)

        eligible_policies = _parse_eligible_policies(d.pop("eligiblePolicies"))


        update_airbnb_booking_settings_response_200_data_settings_cancellation = cls(
            short_stay_policy=short_stay_policy,
            short_stay_policy_id=short_stay_policy_id,
            long_stay_policy=long_stay_policy,
            non_refundable=non_refundable,
            eligible_policies=eligible_policies,
        )


        update_airbnb_booking_settings_response_200_data_settings_cancellation.additional_properties = d
        return update_airbnb_booking_settings_response_200_data_settings_cancellation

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
