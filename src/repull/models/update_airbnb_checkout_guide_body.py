from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_airbnb_checkout_guide_body_lock_up_type_0 import UpdateAirbnbCheckoutGuideBodyLockUpType0





T = TypeVar("T", bound="UpdateAirbnbCheckoutGuideBody")



@_attrs_define
class UpdateAirbnbCheckoutGuideBody:
    """ 
        Attributes:
            requests_before_checkout (None | str | Unset):
            lock_up (None | Unset | UpdateAirbnbCheckoutGuideBodyLockUpType0):
     """

    requests_before_checkout: None | str | Unset = UNSET
    lock_up: None | Unset | UpdateAirbnbCheckoutGuideBodyLockUpType0 = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_airbnb_checkout_guide_body_lock_up_type_0 import UpdateAirbnbCheckoutGuideBodyLockUpType0
        requests_before_checkout: None | str | Unset
        if isinstance(self.requests_before_checkout, Unset):
            requests_before_checkout = UNSET
        else:
            requests_before_checkout = self.requests_before_checkout

        lock_up: dict[str, Any] | None | Unset
        if isinstance(self.lock_up, Unset):
            lock_up = UNSET
        elif isinstance(self.lock_up, UpdateAirbnbCheckoutGuideBodyLockUpType0):
            lock_up = self.lock_up.to_dict()
        else:
            lock_up = self.lock_up


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if requests_before_checkout is not UNSET:
            field_dict["requestsBeforeCheckout"] = requests_before_checkout
        if lock_up is not UNSET:
            field_dict["lockUp"] = lock_up

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_airbnb_checkout_guide_body_lock_up_type_0 import UpdateAirbnbCheckoutGuideBodyLockUpType0
        d = dict(src_dict)
        def _parse_requests_before_checkout(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        requests_before_checkout = _parse_requests_before_checkout(d.pop("requestsBeforeCheckout", UNSET))


        def _parse_lock_up(data: object) -> None | Unset | UpdateAirbnbCheckoutGuideBodyLockUpType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                lock_up_type_0 = UpdateAirbnbCheckoutGuideBodyLockUpType0.from_dict(data)



                return lock_up_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateAirbnbCheckoutGuideBodyLockUpType0, data)

        lock_up = _parse_lock_up(d.pop("lockUp", UNSET))


        update_airbnb_checkout_guide_body = cls(
            requests_before_checkout=requests_before_checkout,
            lock_up=lock_up,
        )

        return update_airbnb_checkout_guide_body

