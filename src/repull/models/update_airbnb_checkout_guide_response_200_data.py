from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_airbnb_checkout_guide_response_200_data_requests_source import UpdateAirbnbCheckoutGuideResponse200DataRequestsSource
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.update_airbnb_checkout_guide_response_200_data_lock_up import UpdateAirbnbCheckoutGuideResponse200DataLockUp





T = TypeVar("T", bound="UpdateAirbnbCheckoutGuideResponse200Data")



@_attrs_define
class UpdateAirbnbCheckoutGuideResponse200Data:
    """ 
        Attributes:
            requests_before_checkout (None | str | Unset): What the guest is asked to do before leaving, as one text. `null`
                when empty. Example: Please close all windows before you leave..
            lock_up (UpdateAirbnbCheckoutGuideResponse200DataLockUp | Unset): The "lock up" checkout step and its note.
                `detail` is `null` when there is no note or lock-up is off.
            requests_source (UpdateAirbnbCheckoutGuideResponse200DataRequestsSource | Unset): Where the request fields come
                from: `airbnb` = Repull's copy of Airbnb's current read (see `requestsSyncedAt`); `legacy_sync` = the listing
                has not been read on Airbnb's newer API yet, so the values come from the older sync (it has no local rules or
                quiet hours); `none` = no data yet. `?source=live` reads Airbnb now.
            requests_synced_at (datetime.datetime | None | Unset): When Repull last read these fields from Airbnb.
     """

    requests_before_checkout: None | str | Unset = UNSET
    lock_up: UpdateAirbnbCheckoutGuideResponse200DataLockUp | Unset = UNSET
    requests_source: UpdateAirbnbCheckoutGuideResponse200DataRequestsSource | Unset = UNSET
    requests_synced_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_airbnb_checkout_guide_response_200_data_lock_up import UpdateAirbnbCheckoutGuideResponse200DataLockUp
        requests_before_checkout: None | str | Unset
        if isinstance(self.requests_before_checkout, Unset):
            requests_before_checkout = UNSET
        else:
            requests_before_checkout = self.requests_before_checkout

        lock_up: dict[str, Any] | Unset = UNSET
        if not isinstance(self.lock_up, Unset):
            lock_up = self.lock_up.to_dict()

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
        if requests_before_checkout is not UNSET:
            field_dict["requestsBeforeCheckout"] = requests_before_checkout
        if lock_up is not UNSET:
            field_dict["lockUp"] = lock_up
        if requests_source is not UNSET:
            field_dict["requestsSource"] = requests_source
        if requests_synced_at is not UNSET:
            field_dict["requestsSyncedAt"] = requests_synced_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_airbnb_checkout_guide_response_200_data_lock_up import UpdateAirbnbCheckoutGuideResponse200DataLockUp
        d = dict(src_dict)
        def _parse_requests_before_checkout(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        requests_before_checkout = _parse_requests_before_checkout(d.pop("requestsBeforeCheckout", UNSET))


        _lock_up = d.pop("lockUp", UNSET)
        lock_up: UpdateAirbnbCheckoutGuideResponse200DataLockUp | Unset
        if isinstance(_lock_up,  Unset):
            lock_up = UNSET
        else:
            lock_up = UpdateAirbnbCheckoutGuideResponse200DataLockUp.from_dict(_lock_up)




        _requests_source = d.pop("requestsSource", UNSET)
        requests_source: UpdateAirbnbCheckoutGuideResponse200DataRequestsSource | Unset
        if isinstance(_requests_source,  Unset):
            requests_source = UNSET
        else:
            requests_source = UpdateAirbnbCheckoutGuideResponse200DataRequestsSource(_requests_source)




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


        update_airbnb_checkout_guide_response_200_data = cls(
            requests_before_checkout=requests_before_checkout,
            lock_up=lock_up,
            requests_source=requests_source,
            requests_synced_at=requests_synced_at,
        )


        update_airbnb_checkout_guide_response_200_data.additional_properties = d
        return update_airbnb_checkout_guide_response_200_data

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
