from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="SubmitStreamlineCredentialsBodyCredentials")



@_attrs_define
class SubmitStreamlineCredentialsBodyCredentials:
    """ The Streamline token pair and distributor code. Snake_case spellings of these four fields are accepted too.

        Attributes:
            token_key (str): Token key from Streamline's onboarding email.
            token_secret (str): Token secret from Streamline's onboarding email.
            distributor_code (str): The distributor code created for Repull in Streamline → Distribution Manager →
                Distributors.
            advertiser_id (str | Unset): The property manager's advertiser id in Repull's Streamline partner feed. Only when
                Repull asks for it; otherwise it is resolved automatically. Example: 3b3ghi.
     """

    token_key: str
    token_secret: str
    distributor_code: str
    advertiser_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        token_key = self.token_key

        token_secret = self.token_secret

        distributor_code = self.distributor_code

        advertiser_id = self.advertiser_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "tokenKey": token_key,
            "tokenSecret": token_secret,
            "distributorCode": distributor_code,
        })
        if advertiser_id is not UNSET:
            field_dict["advertiserId"] = advertiser_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        token_key = d.pop("tokenKey")

        token_secret = d.pop("tokenSecret")

        distributor_code = d.pop("distributorCode")

        advertiser_id = d.pop("advertiserId", UNSET)

        submit_streamline_credentials_body_credentials = cls(
            token_key=token_key,
            token_secret=token_secret,
            distributor_code=distributor_code,
            advertiser_id=advertiser_id,
        )


        submit_streamline_credentials_body_credentials.additional_properties = d
        return submit_streamline_credentials_body_credentials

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
