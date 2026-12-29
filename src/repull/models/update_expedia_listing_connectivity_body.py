from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="UpdateExpediaListingConnectivityBody")



@_attrs_define
class UpdateExpediaListingConnectivityBody:
    """ 
        Example:
            {'rateAutoRenewal': False}

        Attributes:
            rate_auto_renewal (bool): `false`: Expedia stops extending the rates and availability by itself. `true`: it
                extends them again.
     """

    rate_auto_renewal: bool





    def to_dict(self) -> dict[str, Any]:
        rate_auto_renewal = self.rate_auto_renewal


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "rateAutoRenewal": rate_auto_renewal,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        rate_auto_renewal = d.pop("rateAutoRenewal")

        update_expedia_listing_connectivity_body = cls(
            rate_auto_renewal=rate_auto_renewal,
        )

        return update_expedia_listing_connectivity_body

