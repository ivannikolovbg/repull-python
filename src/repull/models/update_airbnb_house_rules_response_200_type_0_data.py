from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_airbnb_house_rules_response_200_type_0_data_requests_source import UpdateAirbnbHouseRulesResponse200Type0DataRequestsSource
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.update_airbnb_house_rules_response_200_type_0_data_local_rules_type_0 import UpdateAirbnbHouseRulesResponse200Type0DataLocalRulesType0
  from ..models.update_airbnb_house_rules_response_200_type_0_data_quiet_hours_type_0 import UpdateAirbnbHouseRulesResponse200Type0DataQuietHoursType0





T = TypeVar("T", bound="UpdateAirbnbHouseRulesResponse200Type0Data")



@_attrs_define
class UpdateAirbnbHouseRulesResponse200Type0Data:
    """ 
        Attributes:
            requests_during_stay (None | str | Unset):
            local_rules (None | Unset | UpdateAirbnbHouseRulesResponse200Type0DataLocalRulesType0): Rules set by a
                homeowners association or the local government, including any fines. `null` when the listing has none.
            quiet_hours (None | Unset | UpdateAirbnbHouseRulesResponse200Type0DataQuietHoursType0): One quiet-hours window,
                whole hours on a 24 h clock. `null` when the listing has none.
            requests_source (UpdateAirbnbHouseRulesResponse200Type0DataRequestsSource | Unset): Where the request fields
                come from: `airbnb` = Repull's copy of Airbnb's current read (see `requestsSyncedAt`); `legacy_sync` = the
                listing has not been read on Airbnb's newer API yet, so the values come from the older sync (it has no local
                rules or quiet hours); `none` = no data yet. `?source=live` reads Airbnb now.
            requests_synced_at (datetime.datetime | None | Unset): When Repull last read these fields from Airbnb.
     """

    requests_during_stay: None | str | Unset = UNSET
    local_rules: None | Unset | UpdateAirbnbHouseRulesResponse200Type0DataLocalRulesType0 = UNSET
    quiet_hours: None | Unset | UpdateAirbnbHouseRulesResponse200Type0DataQuietHoursType0 = UNSET
    requests_source: UpdateAirbnbHouseRulesResponse200Type0DataRequestsSource | Unset = UNSET
    requests_synced_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_airbnb_house_rules_response_200_type_0_data_local_rules_type_0 import UpdateAirbnbHouseRulesResponse200Type0DataLocalRulesType0
        from ..models.update_airbnb_house_rules_response_200_type_0_data_quiet_hours_type_0 import UpdateAirbnbHouseRulesResponse200Type0DataQuietHoursType0
        requests_during_stay: None | str | Unset
        if isinstance(self.requests_during_stay, Unset):
            requests_during_stay = UNSET
        else:
            requests_during_stay = self.requests_during_stay

        local_rules: dict[str, Any] | None | Unset
        if isinstance(self.local_rules, Unset):
            local_rules = UNSET
        elif isinstance(self.local_rules, UpdateAirbnbHouseRulesResponse200Type0DataLocalRulesType0):
            local_rules = self.local_rules.to_dict()
        else:
            local_rules = self.local_rules

        quiet_hours: dict[str, Any] | None | Unset
        if isinstance(self.quiet_hours, Unset):
            quiet_hours = UNSET
        elif isinstance(self.quiet_hours, UpdateAirbnbHouseRulesResponse200Type0DataQuietHoursType0):
            quiet_hours = self.quiet_hours.to_dict()
        else:
            quiet_hours = self.quiet_hours

        requests_source: str | Unset = UNSET
        if not isinstance(self.requests_source, Unset):
            requests_source = self.requests_source.value


        requests_synced_at: None | str | Unset
        if isinstance(self.requests_synced_at, Unset):
            requests_synced_at = UNSET
        elif isinstance(self.requests_synced_at, datetime.datetime):
            requests_synced_at = self.requests_synced_at.isoformat()
        else:
            requests_synced_at = self.requests_synced_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if requests_during_stay is not UNSET:
            field_dict["requestsDuringStay"] = requests_during_stay
        if local_rules is not UNSET:
            field_dict["localRules"] = local_rules
        if quiet_hours is not UNSET:
            field_dict["quietHours"] = quiet_hours
        if requests_source is not UNSET:
            field_dict["requestsSource"] = requests_source
        if requests_synced_at is not UNSET:
            field_dict["requestsSyncedAt"] = requests_synced_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_airbnb_house_rules_response_200_type_0_data_local_rules_type_0 import UpdateAirbnbHouseRulesResponse200Type0DataLocalRulesType0
        from ..models.update_airbnb_house_rules_response_200_type_0_data_quiet_hours_type_0 import UpdateAirbnbHouseRulesResponse200Type0DataQuietHoursType0
        d = dict(src_dict)
        def _parse_requests_during_stay(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        requests_during_stay = _parse_requests_during_stay(d.pop("requestsDuringStay", UNSET))


        def _parse_local_rules(data: object) -> None | Unset | UpdateAirbnbHouseRulesResponse200Type0DataLocalRulesType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                local_rules_type_0 = UpdateAirbnbHouseRulesResponse200Type0DataLocalRulesType0.from_dict(data)



                return local_rules_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateAirbnbHouseRulesResponse200Type0DataLocalRulesType0, data)

        local_rules = _parse_local_rules(d.pop("localRules", UNSET))


        def _parse_quiet_hours(data: object) -> None | Unset | UpdateAirbnbHouseRulesResponse200Type0DataQuietHoursType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                quiet_hours_type_0 = UpdateAirbnbHouseRulesResponse200Type0DataQuietHoursType0.from_dict(data)



                return quiet_hours_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateAirbnbHouseRulesResponse200Type0DataQuietHoursType0, data)

        quiet_hours = _parse_quiet_hours(d.pop("quietHours", UNSET))


        _requests_source = d.pop("requestsSource", UNSET)
        requests_source: UpdateAirbnbHouseRulesResponse200Type0DataRequestsSource | Unset
        if isinstance(_requests_source,  Unset):
            requests_source = UNSET
        else:
            requests_source = UpdateAirbnbHouseRulesResponse200Type0DataRequestsSource(_requests_source)




        def _parse_requests_synced_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                requests_synced_at_type_0 = isoparse(data)



                return requests_synced_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        requests_synced_at = _parse_requests_synced_at(d.pop("requestsSyncedAt", UNSET))


        update_airbnb_house_rules_response_200_type_0_data = cls(
            requests_during_stay=requests_during_stay,
            local_rules=local_rules,
            quiet_hours=quiet_hours,
            requests_source=requests_source,
            requests_synced_at=requests_synced_at,
        )


        update_airbnb_house_rules_response_200_type_0_data.additional_properties = d
        return update_airbnb_house_rules_response_200_type_0_data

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
