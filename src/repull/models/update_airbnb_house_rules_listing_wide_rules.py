from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_airbnb_house_rules_listing_wide_rules_local_rules_type_0 import UpdateAirbnbHouseRulesListingWideRulesLocalRulesType0
  from ..models.update_airbnb_house_rules_listing_wide_rules_quiet_hours_type_0 import UpdateAirbnbHouseRulesListingWideRulesQuietHoursType0





T = TypeVar("T", bound="UpdateAirbnbHouseRulesListingWideRules")



@_attrs_define
class UpdateAirbnbHouseRulesListingWideRules:
    """ 
        Attributes:
            requests_during_stay (None | str | Unset):
            local_rules (None | Unset | UpdateAirbnbHouseRulesListingWideRulesLocalRulesType0):
            quiet_hours (None | Unset | UpdateAirbnbHouseRulesListingWideRulesQuietHoursType0):
     """

    requests_during_stay: None | str | Unset = UNSET
    local_rules: None | Unset | UpdateAirbnbHouseRulesListingWideRulesLocalRulesType0 = UNSET
    quiet_hours: None | Unset | UpdateAirbnbHouseRulesListingWideRulesQuietHoursType0 = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_airbnb_house_rules_listing_wide_rules_local_rules_type_0 import UpdateAirbnbHouseRulesListingWideRulesLocalRulesType0
        from ..models.update_airbnb_house_rules_listing_wide_rules_quiet_hours_type_0 import UpdateAirbnbHouseRulesListingWideRulesQuietHoursType0
        requests_during_stay: None | str | Unset
        if isinstance(self.requests_during_stay, Unset):
            requests_during_stay = UNSET
        else:
            requests_during_stay = self.requests_during_stay

        local_rules: dict[str, Any] | None | Unset
        if isinstance(self.local_rules, Unset):
            local_rules = UNSET
        elif isinstance(self.local_rules, UpdateAirbnbHouseRulesListingWideRulesLocalRulesType0):
            local_rules = self.local_rules.to_dict()
        else:
            local_rules = self.local_rules

        quiet_hours: dict[str, Any] | None | Unset
        if isinstance(self.quiet_hours, Unset):
            quiet_hours = UNSET
        elif isinstance(self.quiet_hours, UpdateAirbnbHouseRulesListingWideRulesQuietHoursType0):
            quiet_hours = self.quiet_hours.to_dict()
        else:
            quiet_hours = self.quiet_hours


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if requests_during_stay is not UNSET:
            field_dict["requestsDuringStay"] = requests_during_stay
        if local_rules is not UNSET:
            field_dict["localRules"] = local_rules
        if quiet_hours is not UNSET:
            field_dict["quietHours"] = quiet_hours

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_airbnb_house_rules_listing_wide_rules_local_rules_type_0 import UpdateAirbnbHouseRulesListingWideRulesLocalRulesType0
        from ..models.update_airbnb_house_rules_listing_wide_rules_quiet_hours_type_0 import UpdateAirbnbHouseRulesListingWideRulesQuietHoursType0
        d = dict(src_dict)
        def _parse_requests_during_stay(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        requests_during_stay = _parse_requests_during_stay(d.pop("requestsDuringStay", UNSET))


        def _parse_local_rules(data: object) -> None | Unset | UpdateAirbnbHouseRulesListingWideRulesLocalRulesType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                local_rules_type_0 = UpdateAirbnbHouseRulesListingWideRulesLocalRulesType0.from_dict(data)



                return local_rules_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateAirbnbHouseRulesListingWideRulesLocalRulesType0, data)

        local_rules = _parse_local_rules(d.pop("localRules", UNSET))


        def _parse_quiet_hours(data: object) -> None | Unset | UpdateAirbnbHouseRulesListingWideRulesQuietHoursType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                quiet_hours_type_0 = UpdateAirbnbHouseRulesListingWideRulesQuietHoursType0.from_dict(data)



                return quiet_hours_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateAirbnbHouseRulesListingWideRulesQuietHoursType0, data)

        quiet_hours = _parse_quiet_hours(d.pop("quietHours", UNSET))


        update_airbnb_house_rules_listing_wide_rules = cls(
            requests_during_stay=requests_during_stay,
            local_rules=local_rules,
            quiet_hours=quiet_hours,
        )

        return update_airbnb_house_rules_listing_wide_rules

